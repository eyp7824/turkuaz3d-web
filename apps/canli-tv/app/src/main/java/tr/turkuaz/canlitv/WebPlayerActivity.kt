package tr.turkuaz.canlitv

import android.annotation.SuppressLint
import android.app.Activity
import android.graphics.Color
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.View
import android.view.ViewGroup
import android.webkit.WebChromeClient
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import android.widget.TextView
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat

/** Yayın sunucusu yalnızca kendi sitesinin oynatıcısından gelen isteği kabul ettiğinde:
 *  sitenin kendi sayfası açılır, yalnızca video tam ekran gösterilir (sayfanın geri kalanı gizli). */
class WebPlayerActivity : Activity() {
    private lateinit var web: WebView
    private val h = Handler(Looper.getMainLooper())
    private var tries = 0

    private val js = """
        (function(){
          var v=document.querySelector('video');
          if(!v){return 0;}
          document.documentElement.style.background='#000';
          Array.prototype.forEach.call(document.body.children,function(e){ if(!e.contains(v)) e.style.display='none'; });
          v.style.cssText='position:fixed!important;top:0;left:0;width:100vw!important;height:100vh!important;z-index:2147483647;background:#000;object-fit:contain';
          var p=v.parentElement; while(p&&p!==document.body){p.style.cssText+=';position:static!important;transform:none!important;overflow:visible!important';p=p.parentElement;}
          v.muted=false; var r=v.play(); if(r&&r.catch){r.catch(function(){v.muted=true;v.play();});}
          return 1;
        })()
    """.trimIndent()

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(b: Bundle?) {
        super.onCreate(b)
        val c = WindowInsetsControllerCompat(window, window.decorView)
        c.hide(WindowInsetsCompat.Type.systemBars())
        c.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        val root = FrameLayout(this).apply { setBackgroundColor(Color.BLACK) }
        web = WebView(this)
        web.settings.apply {
            javaScriptEnabled = true; domStorageEnabled = true
            mediaPlaybackRequiresUserGesture = false
            userAgentString = Http.UA
        }
        web.setBackgroundColor(Color.BLACK)
        web.webChromeClient = WebChromeClient()
        web.webViewClient = object : WebViewClient() {
            override fun onPageFinished(v: WebView, url: String) { tries = 0; poke() }
        }
        root.addView(web, ViewGroup.LayoutParams(-1, -1))
        val t = TextView(this).apply {
            text = intent.getStringExtra("name") ?: ""; setTextColor(Color.WHITE); textSize = 14f
            setPadding(24, 40, 24, 8); visibility = View.GONE
        }
        root.addView(t)
        setContentView(root)
        web.loadUrl(intent.getStringExtra("page") ?: "https://www.cnnturk.com/canli-yayin")
    }

    private fun poke() {
        web.evaluateJavascript(js) { r ->
            if (r != "1" && tries++ < 40) h.postDelayed({ poke() }, 1000)
            else if (r == "1") h.postDelayed({ web.evaluateJavascript(js, null) }, 3000)
        }
    }

    override fun onDestroy() { h.removeCallbacksAndMessages(null); web.destroy(); super.onDestroy() }
}
