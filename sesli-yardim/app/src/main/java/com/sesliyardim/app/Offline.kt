package com.sesliyardim.app

import android.content.Context
import android.media.AudioAttributes
import android.media.AudioFormat
import android.media.AudioTrack
import android.os.Handler
import android.os.Looper
import com.k2fsa.sherpa.onnx.OfflineTts
import com.k2fsa.sherpa.onnx.OfflineTtsConfig
import com.k2fsa.sherpa.onnx.OfflineTtsModelConfig
import com.k2fsa.sherpa.onnx.OfflineTtsVitsModelConfig
import org.json.JSONArray
import java.io.File
import java.util.concurrent.Executors

object Offline {
    private val executor = Executors.newSingleThreadExecutor()
    private val ui = Handler(Looper.getMainLooper())
    @Volatile var speaking = false; private set
    @Volatile var lastError = ""
    private var tts: OfflineTts? = null
    @Synchronized fun model(context: Context, name: String): File {
        val out = File(context.filesDir, "models-v1/$name")
        if (File(out,".ready").isFile) return out
        out.deleteRecursively(); out.mkdirs()
        fun copy(path: String, dest: File) {
            val children = context.assets.list(path) ?: emptyArray()
            if (children.isNotEmpty()) { dest.mkdirs(); children.forEach { copy("$path/$it",File(dest,it)) } }
            else { dest.parentFile?.mkdirs(); context.assets.open(path).use { input -> dest.outputStream().use { input.copyTo(it) } } }
        }
        copy(name,out); File(out,".ready").writeText("1")
        return out
    }
    fun speak(context: Context, text: String, done: (Boolean)->Unit = {}) {
        val ctx=context.applicationContext
        executor.execute {
            speaking=true
            var ok=false
            var track: AudioTrack?=null
            try {
                if (tts==null) {
                    val dir=model(ctx,"tts")
                    tts=OfflineTts(config=OfflineTtsConfig(model=OfflineTtsModelConfig(
                        vits=OfflineTtsVitsModelConfig(model=File(dir,"tr_TR-dfki-medium.onnx").path,tokens=File(dir,"tokens.txt").path,dataDir=File(dir,"espeak-ng-data").path),numThreads=2)))
                }
                val p=Prefs.of(ctx)
                val audio=tts!!.generate(text,0,p.getFloat("speed",1f).coerceIn(.75f,1.25f))
                if(audio.samples.isEmpty()) throw IllegalStateException("Ses boş")
                track=AudioTrack.Builder().setAudioAttributes(AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build()).setAudioFormat(AudioFormat.Builder().setEncoding(AudioFormat.ENCODING_PCM_FLOAT).setSampleRate(audio.sampleRate).setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build()).setBufferSizeInBytes(audio.samples.size*4).setTransferMode(AudioTrack.MODE_STATIC).build()
                track.setVolume(p.getFloat("volume",1f).coerceIn(.2f,1f))
                val written=track.write(audio.samples,0,audio.samples.size,AudioTrack.WRITE_BLOCKING)
                check(written>0)
                track.play(); val deadline=android.os.SystemClock.elapsedRealtime()+audio.samples.size*1000L/audio.sampleRate+1500
                while(track.playbackHeadPosition<written && android.os.SystemClock.elapsedRealtime()<deadline) Thread.sleep(30)
                ok=true
            } catch(e:Throwable) { android.util.Log.e("SesliYardim","TTS error",e); lastError=e.toString() }
            finally { runCatching{track?.release()}; speaking=false; ui.post{done(ok)} }
        }
    }
}
object Prefs {
    fun of(c:Context)=c.getSharedPreferences("settings",Context.MODE_PRIVATE)
    fun profiles(c:Context): List<DoubleArray> = try {
        val arr=JSONArray(of(c).getString("voice","[]")); (0 until arr.length()).map { i -> val a=arr.getJSONArray(i); DoubleArray(a.length()){a.getDouble(it)} }
    } catch(e:Exception){emptyList()}
    fun saveProfiles(c:Context, samples:List<DoubleArray>){
        val arr=JSONArray(); samples.forEach{v-> val a=JSONArray();v.forEach{a.put(it)};arr.put(a)};of(c).edit().putString("voice",arr.toString()).apply()
    }
}
