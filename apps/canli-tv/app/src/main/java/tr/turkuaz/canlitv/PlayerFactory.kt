package tr.turkuaz.canlitv

import android.content.Context
import androidx.media3.common.MediaItem
import androidx.media3.datasource.DefaultHttpDataSource
import androidx.media3.exoplayer.DefaultLoadControl
import androidx.media3.exoplayer.DefaultRenderersFactory
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.exoplayer.hls.HlsMediaSource
import androidx.media3.exoplayer.mediacodec.MediaCodecSelector
import androidx.media3.exoplayer.source.DefaultMediaSourceFactory
import androidx.media3.exoplayer.trackselection.DefaultTrackSelector
import androidx.media3.exoplayer.upstream.DefaultBandwidthMeter

/** Hem ekrandaki oynatıcı hem gizli test oynatıcısı aynı ayarları kullanır.
 *  mod 0: HLS hızlı başlangıç, 1: HLS normal, 2: küçük tampon + uzun zaman aşımı, 3: yazılım çözücü + küçük tampon */
object PlayerFactory {
    val modeNames = listOf("HLS hızlı", "HLS normal", "Küçük tampon", "Yazılım çözücü", "Sessiz video", "Baştan oynat", "Baştan + sessiz")

    fun create(ctx: Context, src: Src, ua: String?, mode: Int): ExoPlayer {
        val small = mode in 2..6
        val http = DefaultHttpDataSource.Factory()
            .setAllowCrossProtocolRedirects(true)
            .setConnectTimeoutMs(if (small) 15000 else 8000).setReadTimeoutMs(if (small) 25000 else 10000)
            .setUserAgent(ua ?: src.userAgent ?: Http.UA)
        src.referrer?.let { http.setDefaultRequestProperties(mapOf("Referer" to it, "Origin" to it.trimEnd('/'))) }
        val meter = DefaultBandwidthMeter.Builder(ctx).setInitialBitrateEstimate(if (small) 4_000_000L else 12_000_000L).build()
        val load = (if (small) DefaultLoadControl.Builder().setBufferDurationsMs(4_000, 12_000, 1_500, 3_000)
                    else DefaultLoadControl.Builder().setBufferDurationsMs(20_000, 60_000, 1_200, 2_500))
            .setPrioritizeTimeOverSizeThresholds(true).build()
        val sel = DefaultTrackSelector(ctx).also {
            it.parameters = it.buildUponParameters().setAllowVideoMixedMimeTypeAdaptiveness(true)
                .setTrackTypeDisabled(androidx.media3.common.C.TRACK_TYPE_AUDIO, mode == 4 || mode == 6).build()
        }
        val rf = DefaultRenderersFactory(ctx).setEnableDecoderFallback(true)
        if (mode == 3) rf.setMediaCodecSelector { mime, secure, tunneling ->
            MediaCodecSelector.DEFAULT.getDecoderInfos(mime, secure, tunneling)
                .sortedBy { if (it.name.startsWith("c2.android") || it.name.startsWith("OMX.google")) 0 else 1 }
        }
        val p = ExoPlayer.Builder(ctx, rf).setBandwidthMeter(meter).setLoadControl(load).setTrackSelector(sel)
            .setMediaSourceFactory(DefaultMediaSourceFactory(http)).build()
        val item = MediaItem.fromUri(src.url)
        if (mode == 0) p.setMediaSource(HlsMediaSource.Factory(http).setAllowChunklessPreparation(true).createMediaSource(item))
        else if (mode >= 5) p.setMediaItem(item, 0L)   // canlı pencerenin başından başla (saat farkı sorunlarına karşı)
        else p.setMediaItem(item)
        return p
    }
}
