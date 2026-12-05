package com.sesliyardim.app

import android.app.*
import android.content.Intent
import android.os.*
import android.telecom.*

class PhoneService:InCallService(){
    companion object {
        @Volatile var instance:PhoneService?=null;private set
        private val calls=mutableListOf<Call>()
        fun current():Call?=synchronized(calls){calls.firstOrNull{it.state==Call.STATE_RINGING}?:calls.firstOrNull()}
        fun ringing()=current()?.state==Call.STATE_RINGING
        fun hasCall()=current()!=null
        fun activeConversation()=synchronized(calls){calls.any{it.state==Call.STATE_ACTIVE||it.state==Call.STATE_DIALING||it.state==Call.STATE_CONNECTING}}
        fun ringAction(answer:Boolean,speaker:Boolean){val c=current()?:return;if(c.state!=Call.STATE_RINGING)return;if(answer){c.answer(VideoProfile.STATE_AUDIO_ONLY);if(speaker)instance?.setAudioRoute(CallAudioState.ROUTE_SPEAKER)}else c.reject(false,null)}
    }
    private val callbacks=mutableMapOf<Call,Call.Callback>()
    private val main=Handler(Looper.getMainLooper())
    private val announced=mutableSetOf<Call>()
    override fun onCreate(){super.onCreate();instance=this}
    override fun onCallAdded(c:Call){super.onCallAdded(c);synchronized(calls){calls.add(c)}
        val cb=object:Call.Callback(){override fun onStateChanged(call:Call,state:Int){refresh(call);if(state==Call.STATE_ACTIVE && Prefs.of(this@PhoneService).getBoolean("speaker",true))setAudioRoute(CallAudioState.ROUTE_SPEAKER)}}
        callbacks[c]=cb;c.registerCallback(cb);refresh(c)
        // The system may restrict UI launches; the notification also opens it.
        runCatching{startActivity(Intent(this,CallActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP))}
    }
    private fun refresh(c:Call){
        val state=c.state
        if(state==Call.STATE_RINGING && announced.add(c)){
            val name=Contacts.caller(this,c.details.handle?.schemeSpecificPart)
            if(Prefs.of(this).getBoolean("announce",true))Offline.speak(this,"$name sizi arıyor. Cevapla veya reddet deyin.")
        }
        val nm=getSystemService(NotificationManager::class.java)
        nm.createNotificationChannel(NotificationChannel("calls","Telefon aramaları",NotificationManager.IMPORTANCE_HIGH).apply{setSound(null,null)})
        val open=PendingIntent.getActivity(this,3,Intent(this,CallActivity::class.java),PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val name=Contacts.caller(this,c.details.handle?.schemeSpecificPart)
        val n=Notification.Builder(this,"calls").setSmallIcon(android.R.drawable.sym_call_incoming).setContentTitle(name).setContentText(if(state==Call.STATE_RINGING)"Gelen arama" else "Telefon görüşmesi").setCategory(Notification.CATEGORY_CALL).setOngoing(true).setContentIntent(open).setFullScreenIntent(open,state==Call.STATE_RINGING).build()
        nm.notify(22,n)
    }
    override fun onBringToForeground(showDialpad:Boolean){startActivity(Intent(this,CallActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_SINGLE_TOP))}
    override fun onCallRemoved(c:Call){callbacks.remove(c)?.let{c.unregisterCallback(it)};announced.remove(c);synchronized(calls){calls.remove(c)};current()?.let{refresh(it)}?:getSystemService(NotificationManager::class.java).cancel(22);super.onCallRemoved(c)}
    override fun onDestroy(){instance=null;super.onDestroy()}
}
