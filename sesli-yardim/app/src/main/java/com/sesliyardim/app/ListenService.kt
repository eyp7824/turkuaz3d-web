package com.sesliyardim.app

import android.Manifest
import android.app.*
import android.content.*
import android.content.pm.PackageManager
import android.content.pm.ServiceInfo
import android.media.*
import android.os.*
import org.json.JSONObject
import org.vosk.Model
import org.vosk.SpeakerModel
import org.vosk.Recognizer

class ListenService: Service() {
    companion object {
        @Volatile var running=false; private set
        @Volatile var status="Dinleme kapalı"; private set
        @Volatile var enrolling=false; private set
        @Volatile var sampleCount=0; private set
        const val ENROLL="enroll";const val STOP="stop"
    }
    private val main=Handler(Looper.getMainLooper())
    private var thread:Thread?=null
    private var lock:PowerManager.WakeLock?=null
    @Volatile private var record:AudioRecord?=null
    private val samples=mutableListOf<DoubleArray>()
    private var armedUntil=0L
    private var pending:Contacts.Person?=null
    private var pendingUntil=0L
    private var lastCallAction=0L
    override fun onBind(i:Intent?)=null
    override fun onStartCommand(i:Intent?, flags:Int,id:Int):Int {
        if(i?.action==STOP){stopSelf();return START_NOT_STICKY}
        if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)!=PackageManager.PERMISSION_GRANTED){stopSelf();return START_NOT_STICKY}
        val nm=getSystemService(NotificationManager::class.java)
        nm.createNotificationChannel(NotificationChannel("listening","Çevrimdışı sesli yardım",NotificationManager.IMPORTANCE_LOW))
        val open=PendingIntent.getActivity(this,1,Intent(this,MainActivity::class.java),PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_UPDATE_CURRENT)
        val stop=PendingIntent.getService(this,2,Intent(this,ListenService::class.java).setAction(STOP),PendingIntent.FLAG_IMMUTABLE)
        val n=Notification.Builder(this,"listening").setSmallIcon(android.R.drawable.ic_btn_speak_now).setContentTitle("Sesli Yardım aktif").setContentText("Mikrofon yerel olarak dinleniyor").setOngoing(true).setContentIntent(open).addAction(Notification.Action.Builder(null,"Durdur",stop).build()).build()
        startForeground(10,n,ServiceInfo.FOREGROUND_SERVICE_TYPE_MICROPHONE)
        if(i?.action==ENROLL){synchronized(samples){samples.clear()};sampleCount=0;enrolling=true;status="Ses tanıtma: 5 uzun cümle söyleyin";armedUntil=0;pending=null}
        if(thread==null){running=true;lock=getSystemService(PowerManager::class.java).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK,"SesliYardim:Listen").apply{setReferenceCounted(false);acquire()};thread=Thread{listen()}.also{it.start()}}
        return START_NOT_STICKY
    }
    private fun listen(){
        var model:Model?=null; var spk:SpeakerModel?=null; var rec:Recognizer?=null
        try {
            status="Türkçe ses modelleri hazırlanıyor…"
            model=Model(Offline.model(this,"asr").path);spk=SpeakerModel(Offline.model(this,"spk").path)
            rec=Recognizer(model,16000f,spk)
            val size=AudioRecord.getMinBufferSize(16000,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT)
            check(size>0)
            val r=AudioRecord(MediaRecorder.AudioSource.VOICE_RECOGNITION,16000,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT,maxOf(size*2,6400)); record=r;check(r.state==AudioRecord.STATE_INITIALIZED);r.startRecording()
            val buf=ShortArray(1600);var skip=false
            status=if(enrolling)"Ses tanıtma: 5 uzun cümle söyleyin" else "Dinleme aktif"
            while(running){
                val n=r.read(buf,0,buf.size);if(n<=0){Thread.sleep(60);continue}
                if(Offline.speaking || PhoneService.activeConversation()){if(!skip){rec.reset();skip=true};continue}
                if(skip){rec.reset();skip=false;continue}
                if(rec.acceptWaveForm(buf,n)) {
                    val obj=JSONObject(rec.result);val txt=obj.optString("text");val a=obj.optJSONArray("spk")
                    val vec=if(a!=null) DoubleArray(a.length()){a.optDouble(it,0.0)} else doubleArrayOf()
                    if(txt.isNotBlank()){val frames=obj.optInt("spk_frames",0);main.post{if(running)handle(txt,vec,frames)}}
                }
            }
        }catch(e:Throwable){if(running){status="Dinleme hatası: ${e.message?:e.javaClass.simpleName}";android.util.Log.e("SesliYardim","ASR",e)}}
        finally{runCatching{record?.stop()};runCatching{record?.release()};record=null;runCatching{rec?.close()};runCatching{spk?.close()};runCatching{model?.close()};main.post{if(running){running=false;stopSelf()}}}
    }
    private fun say(s:String,after:()->Unit={}) { status=s;Offline.speak(this,s){ok->if(!ok)status="Seslendirme hatası";if(running)after()} }
    private fun handle(raw:String,v:DoubleArray,frames:Int){
        val text=Commands.norm(raw);val now=SystemClock.elapsedRealtime()
        if(enrolling){
            if(frames<100||v.isEmpty()||v.any{!it.isFinite()}){status="Daha uzun ve net bir cümle söyleyin";return}
            synchronized(samples){samples.add(v);sampleCount=samples.size
                if(samples.size>=5){Prefs.saveProfiles(this,samples.toList());
                    val loo=samples.indices.map{i->samples.indices.filter{it!=i}.map{j->Commands.cosine(samples[i],samples[j])}.average()}
                    Prefs.of(this).edit().putFloat("spkthr",(loo.minOrNull()!!-0.04).coerceIn(0.40,0.70).toFloat()).apply();enrolling=false;say("Ses profiliniz kaydedildi. Sesli yardım hazır.")}
                else status="Ses örneği $sampleCount / 5. Bir cümle daha söyleyin."
            };return
        }
        // Speaker embedding is a best-effort filter, not secure authentication.
        status="Duyulan: $raw"
        var sc=0.0;var thr=0.55f
        run{
            val profiles=Prefs.profiles(this);if(profiles.size<5){status="Önce sesinizi tanıtın (3. düğme)";return}
            if(frames<35||v.isEmpty()||v.any{!it.isFinite()})return
            thr=Prefs.of(this).getFloat("spkthr",0.55f)
            sc=profiles.map{Commands.cosine(it,v)}.sortedDescending().take(3).average()
            if(sc<thr){status=String.format("Başka ses, yok sayıldı (%.2f<%.2f): %s",sc,thr,raw);return}
            status=String.format("Duyulan (ses %.2f): %s",sc,raw)
        }
        val wake=Prefs.of(this).getString("wake","asistan")?:"asistan"
        val command=Commands.stripWake(text,wake)
        if(PhoneService.ringing()){
            if(now-lastCallAction<3000)return
            val action=command?:text
            if(action in listOf("cevapla","aramayi cevapla","reddet","aramayi reddet")){
                lastCallAction=now;PhoneService.ringAction(action.contains("cevapla"),Prefs.of(this).getBoolean("speaker",true));return
            }
        }
        val p=pending
        if(p!=null && now<pendingUntil && (text=="evet"||text=="onayla"||text=="iptal"||text=="hayir")){
            pending=null;armedUntil=0
            if(text=="evet"||text=="onayla")place(p) else say("Arama iptal edildi.");return
        }
        if(now>=pendingUntil)pending=null
        if(command==null && now>armedUntil && !(sc>=thr+0.03 && Commands.callTarget(text)!=null))return
        val c=command?:text
        if(c.isEmpty()){say("Dinliyorum."){armedUntil=SystemClock.elapsedRealtime()+12000};return}
        armedUntil=0
        if(c=="iptal"){pending=null;say("İptal edildi.");return}
        val target=Commands.callTarget(c)?:return
        if(PhoneService.hasCall()){say("Önce mevcut aramayı bitirin.");return}
        val found=Contacts.resolve(this,target)
        if(found.size!=1){say(if(found.isEmpty())"Rehberde eşleşen kişi bulunamadı." else "Birden fazla kişi bulundu. Tam adını söyleyin veya özel isim tanımlayın.");return}
        val person=found.first()
        if(Prefs.of(this).getBoolean("confirm",true)){pending=person;say("${person.name} aransın mı? Evet veya iptal deyin."){pendingUntil=SystemClock.elapsedRealtime()+15000}}
        else place(person)
    }
    private fun place(p:Contacts.Person){say("${p.name} aranıyor."){if(!Contacts.dial(this,p.number))say("Arama başlatılamadı.")}}
    override fun onDestroy(){running=false;enrolling=false;status="Dinleme kapalı";runCatching{record?.stop()};thread?.interrupt();thread=null;runCatching{if(lock?.isHeld==true)lock?.release()};lock=null;stopForeground(STOP_FOREGROUND_REMOVE);super.onDestroy()}
}
