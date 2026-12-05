package com.sesliyardim.app

import android.Manifest
import android.app.*
import android.app.role.RoleManager
import android.content.*
import android.content.pm.PackageManager
import android.graphics.Color
import android.graphics.Typeface
import android.os.*
import android.provider.Settings
import android.view.*
import android.widget.*

open class BaseActivity:Activity(){
    val green=Color.rgb(0,109,104);val ink=Color.rgb(18,44,47)
    lateinit var root:LinearLayout
    fun dp(n:Int)=(n*resources.displayMetrics.density).toInt()
    fun screen(title:String,subtitle:String){val scroll=ScrollView(this);root=LinearLayout(this).apply{orientation=LinearLayout.VERTICAL;setPadding(dp(20),dp(20),dp(20),dp(28));setBackgroundColor(Color.rgb(244,248,247))};scroll.addView(root);setContentView(scroll);label(title,32,true);label(subtitle,17)}
    fun label(s:String,size:Int=18,bold:Boolean=false):TextView=TextView(this).apply{text=s;textSize=size.toFloat();setTextColor(ink);if(bold)setTypeface(null,Typeface.BOLD);setPadding(0,dp(8),0,dp(8));root.addView(this)}
    fun button(s:String,click:()->Unit):Button=Button(this).apply{text=s;textSize=19f;isAllCaps=false;minHeight=dp(64);setTextColor(Color.WHITE);backgroundTintList=android.content.res.ColorStateList.valueOf(green);setOnClickListener{click()};root.addView(this,LinearLayout.LayoutParams(-1,-2).apply{topMargin=dp(6)})}
    fun toggle(s:String,key:String,default:Boolean){root.addView(Switch(this).apply{text=s;textSize=18f;minHeight=dp(56);isChecked=Prefs.of(this@BaseActivity).getBoolean(key,default);setOnCheckedChangeListener{_,v->Prefs.of(this@BaseActivity).edit().putBoolean(key,v).apply()}})}
    fun toast(s:String)=Toast.makeText(this,s,Toast.LENGTH_LONG).show()
}
class MainActivity:BaseActivity(){
    private val h=Handler(Looper.getMainLooper());private lateinit var status:TextView
    private val refresh=object:Runnable{override fun run(){if(::status.isInitialized)status.text="${if(ListenService.running)"● DİNLEME AÇIK" else "○ DİNLEME KAPALI"}\n${ListenService.status}\nSes profili: ${if(Prefs.profiles(this@MainActivity).size>=5)"Kayıtlı" else "Henüz tanıtılmadı"}";h.postDelayed(this,900)}}
    private val perms get()=listOf(Manifest.permission.RECORD_AUDIO,Manifest.permission.READ_CONTACTS,Manifest.permission.CALL_PHONE)+(if(Build.VERSION.SDK_INT>=33)listOf(Manifest.permission.POST_NOTIFICATIONS) else emptyList())
    override fun onCreate(b:Bundle?){super.onCreate(b);render()}
    override fun onNewIntent(i:Intent){super.onNewIntent(i);setIntent(i);render()}
    private fun render(){screen("Sesli Yardım","Ellerinizi kullanmadan iletişim • İnternetsiz")
        if(intent.action==Intent.ACTION_DIAL){label("Telefon numarası",22,true);val num=EditText(this).apply{inputType=android.text.InputType.TYPE_CLASS_PHONE;setText(intent.data?.schemeSpecificPart?:"");textSize=26f};root.addView(num);button("Ara"){if(checkSelfPermission(Manifest.permission.CALL_PHONE)==PackageManager.PERMISSION_GRANTED){if(!Contacts.dial(this,num.text.toString()))toast("Numarayı kontrol edin") }else requestPermissions(perms.toTypedArray(),1)} }
        status=label("Durum",20,true)
        button("1  •  Gerekli izinleri ver"){val missing=perms.filter{checkSelfPermission(it)!=PackageManager.PERMISSION_GRANTED};if(missing.isEmpty())toast("Gerekli izinler verilmiş")else requestPermissions(missing.toTypedArray(),1)}
        button("2  •  Varsayılan telefon uygulaması yap"){val r=getSystemService(RoleManager::class.java);if(r.isRoleHeld(RoleManager.ROLE_DIALER))toast("Telefon rolü etkin") else startActivityForResult(r.createRequestRoleIntent(RoleManager.ROLE_DIALER),5)}
        button("3  •  Sesimi tanıt"){AlertDialog.Builder(this).setTitle("Kişiye özel ses profili").setMessage("Sessiz bir ortamda, aralarda kısa duraklamalarla beş uzun Türkçe cümle söyleyin. Örnek: Bugün ailemle konuşmak ve telefonumu sesimle kullanmak istiyorum. Ham ses kayıt edilmez. Ses profili kimlik güvenliği garantisi değildir.").setPositiveButton("Başla"){_,_->startListen(true)}.setNegativeButton("Vazgeç",null).show()}
        button("4  •  Dinlemeyi başlat"){startListen(false)}
        button("Dinlemeyi durdur"){stopService(Intent(this,ListenService::class.java))}
        button("Türkçe asistan sesini dinle"){Offline.speak(this,"Merhaba. Sesli yardıma hoş geldiniz. Anneniz sizi arıyor. Aramayı cevaplamak için cevapla deyin."){if(!it)toast("Ses motoru çalışmadı: "+Offline.lastError)}}
        label("Rehber ve komutlar",24,true)
        button("Anne, baba veya özel isim tanımla"){alias()}
        button("Uyandırma sözcüğünü değiştir"){val e=EditText(this).apply{setText(Prefs.of(this@MainActivity).getString("wake","asistan"));setSingleLine()};AlertDialog.Builder(this).setTitle("Uyandırma sözcüğü").setMessage("Türkçe modelde ‘Asistan’ önerilir. ‘ChatGPT’ veya başka bir sözcük seçilebilir; algılama başarısı test edilmelidir.").setView(e).setPositiveButton("Kaydet"){_,_->val v=e.text.toString().trim();if(Commands.norm(v).isNotEmpty())Prefs.of(this).edit().putString("wake",v).apply()}.setNegativeButton("Vazgeç",null).show()}
        label("Örnek: Asistan, annemi ara.\nGelen arama: Cevapla / Reddet.",17)
        toggle("Arayan kişinin adını seslendir","announce",true);toggle("Aramada hoparlörü aç","speaker",true);toggle("Aramadan önce sesli onay iste","confirm",true)
        label("Ses seviyesi",19,true);root.addView(SeekBar(this).apply{max=80;progress=((Prefs.of(this@MainActivity).getFloat("volume",1f)-.2f)*100).toInt();setOnSeekBarChangeListener(object:SeekBar.OnSeekBarChangeListener{override fun onProgressChanged(s:SeekBar,p:Int,u:Boolean){Prefs.of(this@MainActivity).edit().putFloat("volume",.2f+p/100f).apply()};override fun onStartTrackingTouch(s:SeekBar){};override fun onStopTrackingTouch(s:SeekBar){}})})
        label("Konuşma hızı",19,true);root.addView(SeekBar(this).apply{max=50;progress=((Prefs.of(this@MainActivity).getFloat("speed",1f)-.75f)*100).toInt();setOnSeekBarChangeListener(object:SeekBar.OnSeekBarChangeListener{override fun onProgressChanged(s:SeekBar,p:Int,u:Boolean){Prefs.of(this@MainActivity).edit().putFloat("speed",.75f+p/100f).apply()};override fun onStartTrackingTouch(s:SeekBar){};override fun onStopTrackingTouch(s:SeekBar){}})})
        button("Ses profilimi sil"){AlertDialog.Builder(this).setMessage("Kayıtlı ses profili silinsin mi?").setPositiveButton("Sil"){_,_->stopService(Intent(this,ListenService::class.java));Prefs.saveProfiles(this,emptyList());toast("Ses profili silindi")}.setNegativeButton("Vazgeç",null).show()}
        button("Telefon numarasıyla ara"){val i=Intent(Intent.ACTION_DIAL,android.net.Uri.parse("tel:")).setClass(this,MainActivity::class.java);startActivity(i)}
        button("Pil ve arka plan ayarları"){startActivity(Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS))}
        label("Dinleme için mikrofon bildirimi açık kalır. Telefon yeniden başlarsa uygulamayı açıp dinlemeyi yeniden başlatın. Bu uygulama acil yardım sistemi değildir.",16)
    }
    private fun startListen(enroll:Boolean){val missing=perms.filter{checkSelfPermission(it)!=PackageManager.PERMISSION_GRANTED};if(missing.isNotEmpty()){requestPermissions(missing.toTypedArray(),1);toast("İzinleri verdikten sonra tekrar başlatın");return};if(!enroll&&Prefs.profiles(this).size<5){toast("Önce sesinizi tanıtın");return};val i=Intent(this,ListenService::class.java);if(enroll)i.action=ListenService.ENROLL;try{startForegroundService(i)}catch(e:Exception){toast("Dinleme başlatılamadı: ${e.message}")}}
    private fun alias(){if(checkSelfPermission(Manifest.permission.READ_CONTACTS)!=PackageManager.PERMISSION_GRANTED){requestPermissions(arrayOf(Manifest.permission.READ_CONTACTS),1);return};val list=Contacts.all(this);if(list.isEmpty()){toast("Rehber boş veya erişilemiyor");return};val e=EditText(this).apply{hint="Örneğin: annemi"};AlertDialog.Builder(this).setTitle("Söyleyeceğiniz özel isim").setView(e).setPositiveButton("Kişiyi seç"){_,_->val a=e.text.toString().trim();if(Commands.norm(a).isBlank())return@setPositiveButton;AlertDialog.Builder(this).setTitle("Rehberden kişiyi seçin").setItems(list.map{"${it.name} — ${it.number}"}.toTypedArray()){_,idx->Contacts.setAlias(this,a,list[idx]);toast("$a → ${list[idx].name} kaydedildi")}.show()}.setNegativeButton("Vazgeç",null).show()}
    override fun onResume(){super.onResume();h.removeCallbacks(refresh);h.post(refresh)}
    override fun onPause(){h.removeCallbacks(refresh);super.onPause()}
}
class CallActivity:BaseActivity(){
    private val h=Handler(Looper.getMainLooper());private var lastState=-999
    private val update=object:Runnable{override fun run(){val c=PhoneService.current();if(c==null){finish();return};if(c.state!=lastState){lastState=c.state;render()};h.postDelayed(this,400)}}
    override fun onCreate(b:Bundle?){super.onCreate(b);setShowWhenLocked(true);setTurnScreenOn(true);render()}
    private fun render(){val c=PhoneService.current();screen("Telefon",Contacts.caller(this,c?.details?.handle?.schemeSpecificPart));if(c==null)return
        if(c.state==android.telecom.Call.STATE_RINGING){button("CEVAPLA"){PhoneService.ringAction(true,Prefs.of(this).getBoolean("speaker",true))};button("REDDET"){PhoneService.ringAction(false,false)}}else{button("Aramayı bitir"){c.disconnect()};button("Hoparlörü aç"){PhoneService.instance?.setAudioRoute(android.telecom.CallAudioState.ROUTE_SPEAKER)};button("Telefon ahizesi"){PhoneService.instance?.setAudioRoute(android.telecom.CallAudioState.ROUTE_EARPIECE)};button("Mikrofonu kapat"){PhoneService.instance?.setMuted(true)};button("Mikrofonu aç"){PhoneService.instance?.setMuted(false)};label("Tuş takımı",20,true);val row=LinearLayout(this);root.addView(row);("123456789*0#").forEachIndexed{i,ch->val b=Button(this).apply{text=ch.toString();setOnClickListener{c.playDtmfTone(ch);h.postDelayed({c.stopDtmfTone()},180)}};if(i%3==0&&i!=0){val r=LinearLayout(this);root.addView(r);r.addView(b,LinearLayout.LayoutParams(0,dp(56),1f))}else{(root.getChildAt(root.childCount-1) as? LinearLayout)?.addView(b,LinearLayout.LayoutParams(0,dp(56),1f))}}}}
    override fun onResume(){super.onResume();h.post(update)}
    override fun onPause(){h.removeCallbacks(update);super.onPause()}
}
