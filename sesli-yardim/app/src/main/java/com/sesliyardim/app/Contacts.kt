package com.sesliyardim.app

import android.content.Context
import android.net.Uri
import android.provider.ContactsContract
import android.provider.ContactsContract.CommonDataKinds.Phone
import android.telecom.TelecomManager
import android.os.Bundle
import org.json.JSONObject

object Contacts {
    data class Person(val name:String,val number:String)
    fun all(c:Context):List<Person> {
        val out=mutableListOf<Person>()
        try { c.contentResolver.query(Phone.CONTENT_URI,arrayOf(Phone.DISPLAY_NAME,Phone.NUMBER),null,null,Phone.DISPLAY_NAME+" ASC")?.use { q -> while(q.moveToNext()) { val name=q.getString(0)?:continue; val number=q.getString(1)?:continue; if(name.isNotBlank()&&number.isNotBlank())out.add(Person(name,number)) } } }catch(_:SecurityException){}
        return out.distinctBy{it.name+":"+it.number}
    }
    fun aliases(c:Context)=try{JSONObject(Prefs.of(c).getString("aliases","{}"))}catch(e:Exception){JSONObject()}
    fun setAlias(c:Context,alias:String,p:Person){val a=aliases(c);a.put(Commands.norm(alias),JSONObject().put("name",p.name).put("number",p.number));Prefs.of(c).edit().putString("aliases",a.toString()).apply()}
    fun resolve(c:Context,target:String):List<Person>{
        val n=Commands.norm(target); val a=aliases(c).optJSONObject(n)
        val people=all(c)
        if(a!=null) return people.filter{it.number==a.optString("number")&&it.name==a.optString("name")}.take(1)
        val base=Regex("(yi|yu|ni|nu|i|u)$").replace(n,"");val dat=Regex("(ye|ya|e|a)$").replace(n,"")
        val kin=mapOf("anne" to listOf("anne","annem","anneciğim","annecigim","anne"),"annem" to listOf("annem","anne"),"baba" to listOf("baba","babam"),"babam" to listOf("babam","baba"),"esim" to listOf("esim","karim","kocam"),"kardesim" to listOf("kardesim","kardes"))
        val keys=(kin[base]?:kin[dat]?:kin[n]?:listOf(base,dat,n)).map{Commands.norm(it)}.toSet()+setOf(n,base,dat)
        return people.filter{p->val pn=Commands.norm(p.name);pn in keys||keys.any{k->k in Commands.nameForms(p.name)}}.distinctBy{it.number}
    }
    fun caller(c:Context,number:String?):String {
        if(number.isNullOrBlank())return "Gizli veya bilinmeyen numara"
        val uri=Uri.withAppendedPath(ContactsContract.PhoneLookup.CONTENT_FILTER_URI,Uri.encode(number))
        return try {c.contentResolver.query(uri,arrayOf(ContactsContract.PhoneLookup.DISPLAY_NAME),null,null,null)?.use{if(it.moveToFirst())it.getString(0) else null}?:"Bilinmeyen numara"}catch(_:Exception){"Bilinmeyen numara"}
    }
    fun dial(c:Context, number:String):Boolean=try{
        // No USSD/MMI. Emergency calling must remain available via the system dialer.
        val n=number.replace(Regex("[ ()-]"),"")
        require(n.matches(Regex("\\+?[0-9]{3,15}")))
        c.getSystemService(TelecomManager::class.java).placeCall(Uri.fromParts("tel",n,null),Bundle());true
    }catch(e:Exception){false}
}
