package tr.turkuaz.canlitv

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.os.Handler
import android.os.Looper
import android.util.LruCache
import android.widget.ImageView
import java.net.URL
import java.util.concurrent.Executors

object Logos {
    private val cache = LruCache<String, Bitmap>(150)
    private val pool = Executors.newFixedThreadPool(4)
    private val main = Handler(Looper.getMainLooper())

    fun load(url: String, v: ImageView) {
        v.tag = url
        v.setImageDrawable(null)
        if (url.isEmpty()) return
        cache.get(url)?.let { v.setImageBitmap(it); return }
        pool.execute {
            try {
                val c = URL(url).openConnection()
                c.connectTimeout = 8000; c.readTimeout = 8000
                val opts = BitmapFactory.Options().apply { inSampleSize = 2 }
                val b = c.getInputStream().use { BitmapFactory.decodeStream(it, null, opts) }
                if (b != null) { cache.put(url, b); main.post { if (v.tag == url) v.setImageBitmap(b) } }
            } catch (_: Exception) {}
        }
    }
}
