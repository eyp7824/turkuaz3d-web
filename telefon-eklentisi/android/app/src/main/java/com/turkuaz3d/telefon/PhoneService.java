package com.turkuaz3d.telefon;

import android.accessibilityservice.AccessibilityService;
import android.accessibilityservice.GestureDescription;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.graphics.Bitmap;
import android.graphics.Path;
import android.graphics.Rect;
import android.net.Uri;
import android.os.Bundle;
import android.os.PowerManager;
import android.util.Base64;
import android.view.Display;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

/**
 * Röleden (Cloudflare Worker) komut çeker, telefonda uygular, sonucu geri yollar.
 * Claude -> röle -> bu servis. Arada bilgisayar yok.
 */
public class PhoneService extends AccessibilityService {
    static volatile boolean calisiyor = false;
    static volatile String sonDurum = "başlamadı";
    private volatile boolean dongu = false;
    private Thread is;

    @Override public void onAccessibilityEvent(AccessibilityEvent e) { }
    @Override public void onInterrupt() { }

    @Override
    protected void onServiceConnected() {
        calisiyor = true;
        dongu = true;
        is = new Thread(this::donguCalistir, "telefon-role");
        is.start();
    }

    @Override
    public boolean onUnbind(Intent i) {
        calisiyor = false;
        dongu = false;
        if (is != null) is.interrupt();
        return super.onUnbind(i);
    }

    // ---------- röle döngüsü ----------
    private void donguCalistir() {
        while (dongu) {
            SharedPreferences p = getSharedPreferences(MainActivity.PREFS, MODE_PRIVATE);
            String url = p.getString("url", ""), token = p.getString("token", "");
            if (url.isEmpty() || token.isEmpty()) {
                sonDurum = "ayar eksik";
                uyu(3000);
                continue;
            }
            try {
                HttpURLConnection c = (HttpURLConnection) new URL(url + "/poll").openConnection();
                c.setRequestProperty("Authorization", "Bearer " + token);
                c.setConnectTimeout(10000);
                c.setReadTimeout(40000);
                int kod = c.getResponseCode();
                if (kod == 200) {
                    sonDurum = "bağlı";
                    JSONObject cmd = new JSONObject(oku(c.getInputStream()));
                    JSONObject sonuc = calistir(cmd.getString("action"), cmd.optJSONObject("args"));
                    gonder(url + "/result/" + cmd.getString("id"), token, sonuc);
                } else if (kod == 204) {
                    sonDurum = "bağlı";
                } else {
                    sonDurum = "röle hatası " + kod + (kod == 401 ? " (token yanlış)" : "");
                    uyu(5000);
                }
            } catch (Exception e) {
                if (!dongu) return;
                sonDurum = "bağlantı yok: " + e.getClass().getSimpleName();
                uyu(4000);
            }
        }
    }

    private void uyu(long ms) {
        try { Thread.sleep(ms); } catch (InterruptedException ignored) { }
    }

    private static String oku(InputStream in) throws Exception {
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        byte[] buf = new byte[8192];
        int n;
        while ((n = in.read(buf)) > 0) o.write(buf, 0, n);
        return o.toString("UTF-8");
    }

    private void gonder(String url, String token, JSONObject s) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setRequestMethod("POST");
        c.setDoOutput(true);
        c.setRequestProperty("Authorization", "Bearer " + token);
        c.setRequestProperty("Content-Type", "application/json");
        c.setConnectTimeout(10000);
        c.setReadTimeout(15000);
        try (OutputStream os = c.getOutputStream()) { os.write(s.toString().getBytes("UTF-8")); }
        c.getResponseCode();
        c.disconnect();
    }

    // ---------- komutlar ----------
    private JSONObject calistir(String a, JSONObject g) {
        JSONObject r = new JSONObject();
        if (g == null) g = new JSONObject();
        try {
            switch (a) {
                case "ping": r.put("mesaj", "pong"); break;
                case "tree": r.put("ogeler", ogeler()); break;
                case "screenshot": r.put("jpeg_base64", ekranGoruntusu()); break;
                case "tap": r.put("tamam", hareket(g.getDouble("x"), g.getDouble("y"), g.getDouble("x"), g.getDouble("y"), 60)); break;
                case "swipe": r.put("tamam", hareket(g.getDouble("x1"), g.getDouble("y1"), g.getDouble("x2"), g.getDouble("y2"), g.optLong("ms", 300))); break;
                case "click_text": r.put("mesaj", metneTikla(g.getString("text"))); break;
                case "type": r.put("mesaj", yaz(g.getString("text"), g.optBoolean("replace", false))); break;
                case "key": r.put("mesaj", tus(g.getString("name"))); break;
                case "open_app": r.put("mesaj", uygulamaAc(g.getString("name"))); break;
                case "apps": r.put("uygulamalar", uygulamalar()); break;
                case "open_url": baslat(new Intent(Intent.ACTION_VIEW, Uri.parse(g.getString("url")))); r.put("mesaj", "açıldı"); break;
                case "dial": baslat(new Intent(Intent.ACTION_DIAL, Uri.parse("tel:" + g.getString("number")))); r.put("mesaj", "çevirici açıldı (arama başlatılmadı)"); break;
                case "sms_draft": {
                    Intent i = new Intent(Intent.ACTION_SENDTO, Uri.parse("smsto:" + g.getString("number")));
                    i.putExtra("sms_body", g.optString("text", ""));
                    baslat(i);
                    r.put("mesaj", "SMS taslağı açıldı (gönderilmedi)");
                    break;
                }
                case "wake": uyandir(); r.put("mesaj", "ekran uyandırıldı (kilit açılmadı)"); break;
                case "notifications": r.put("bildirimler", NotifService.son()); break;
                default: r.put("hata", "bilinmeyen komut: " + a);
            }
        } catch (Exception e) {
            try { r.put("hata", e.toString()); } catch (Exception ignored) { }
        }
        return r;
    }

    private void baslat(Intent i) {
        i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        startActivity(i);
    }

    private JSONArray ogeler() throws Exception {
        JSONArray liste = new JSONArray();
        AccessibilityNodeInfo kok = getRootInActiveWindow();
        if (kok != null) gez(kok, liste, 0);
        return liste;
    }

    private void gez(AccessibilityNodeInfo n, JSONArray out, int derinlik) throws Exception {
        if (n == null || derinlik > 40 || out.length() > 400) return;
        CharSequence t = n.getText() != null ? n.getText() : n.getContentDescription();
        if (n.isVisibleToUser() && (t != null || n.isClickable() || n.isEditable())) {
            Rect b = new Rect();
            n.getBoundsInScreen(b);
            JSONObject o = new JSONObject();
            o.put("x", b.centerX());
            o.put("y", b.centerY());
            if (t != null) o.put("metin", t.toString());
            if (n.isClickable()) o.put("tikla", true);
            if (n.isEditable()) o.put("duzenlenebilir", true);
            if (n.isScrollable()) o.put("kaydirilir", true);
            String id = n.getViewIdResourceName();
            if (id != null) o.put("id", id.substring(id.indexOf('/') + 1));
            out.put(o);
        }
        for (int i = 0; i < n.getChildCount(); i++) gez(n.getChild(i), out, derinlik + 1);
    }

    private boolean hareket(double x1, double y1, double x2, double y2, long ms) throws Exception {
        Path yol = new Path();
        yol.moveTo((float) x1, (float) y1);
        if (x1 != x2 || y1 != y2) yol.lineTo((float) x2, (float) y2);
        GestureDescription gd = new GestureDescription.Builder()
                .addStroke(new GestureDescription.StrokeDescription(yol, 0, Math.max(ms, 1))).build();
        final CountDownLatch bitti = new CountDownLatch(1);
        final boolean[] ok = {false};
        boolean verildi = dispatchGesture(gd, new GestureResultCallback() {
            @Override public void onCompleted(GestureDescription d) { ok[0] = true; bitti.countDown(); }
            @Override public void onCancelled(GestureDescription d) { bitti.countDown(); }
        }, null);
        if (!verildi) return false;
        bitti.await(5, TimeUnit.SECONDS);
        return ok[0];
    }

    private String metneTikla(String aranan) {
        AccessibilityNodeInfo kok = getRootInActiveWindow();
        if (kok == null) return "ekran okunamadı";
        List<AccessibilityNodeInfo> bulunan = kok.findAccessibilityNodeInfosByText(aranan);
        for (AccessibilityNodeInfo n : bulunan) {
            AccessibilityNodeInfo t = n;
            while (t != null && !t.isClickable()) t = t.getParent();
            if (t != null && t.performAction(AccessibilityNodeInfo.ACTION_CLICK)) return "tıklandı: " + aranan;
        }
        return "bulunamadı veya tıklanamadı: " + aranan;
    }

    private String yaz(String metin, boolean degistir) {
        AccessibilityNodeInfo kok = getRootInActiveWindow();
        AccessibilityNodeInfo f = kok == null ? null : kok.findFocus(AccessibilityNodeInfo.FOCUS_INPUT);
        if (f == null) return "odaklı yazı alanı yok; önce alana dokun";
        CharSequence mevcut = f.getText();
        String yeni = (degistir || mevcut == null || f.isShowingHintText()) ? metin : mevcut + metin;
        Bundle b = new Bundle();
        b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, yeni);
        return f.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b) ? "yazıldı" : "yazılamadı";
    }

    private String tus(String ad) {
        int eylem;
        switch (ad) {
            case "geri": eylem = GLOBAL_ACTION_BACK; break;
            case "ana_ekran": eylem = GLOBAL_ACTION_HOME; break;
            case "son_uygulamalar": eylem = GLOBAL_ACTION_RECENTS; break;
            case "bildirimler": eylem = GLOBAL_ACTION_NOTIFICATIONS; break;
            case "hizli_ayarlar": eylem = GLOBAL_ACTION_QUICK_SETTINGS; break;
            case "kilitle": eylem = GLOBAL_ACTION_LOCK_SCREEN; break;
            default: return "geçerli: geri, ana_ekran, son_uygulamalar, bildirimler, hizli_ayarlar, kilitle";
        }
        return performGlobalAction(eylem) ? "tamam" : "başarısız";
    }

    private List<ResolveInfo> baslatilabilirler() {
        Intent i = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER);
        return getPackageManager().queryIntentActivities(i, 0);
    }

    private JSONArray uygulamalar() throws Exception {
        JSONArray a = new JSONArray();
        PackageManager pm = getPackageManager();
        for (ResolveInfo ri : baslatilabilirler()) {
            JSONObject o = new JSONObject();
            o.put("ad", ri.loadLabel(pm).toString());
            o.put("paket", ri.activityInfo.packageName);
            a.put(o);
        }
        return a;
    }

    private String uygulamaAc(String ad) {
        PackageManager pm = getPackageManager();
        String paket = null;
        String kucuk = ad.toLowerCase(new Locale("tr"));
        for (ResolveInfo ri : baslatilabilirler()) {
            String p = ri.activityInfo.packageName;
            String etiket = ri.loadLabel(pm).toString().toLowerCase(new Locale("tr"));
            if (p.equals(ad) || etiket.equals(kucuk)) { paket = p; break; }
            if (paket == null && etiket.contains(kucuk)) paket = p;
        }
        if (paket == null) return "uygulama bulunamadı: " + ad;
        Intent i = pm.getLaunchIntentForPackage(paket);
        if (i == null) return "açılamadı: " + paket;
        baslat(i);
        return "açıldı: " + paket;
    }

    @SuppressWarnings("deprecation")
    private void uyandir() {
        PowerManager pm = (PowerManager) getSystemService(Context.POWER_SERVICE);
        PowerManager.WakeLock wl = pm.newWakeLock(PowerManager.SCREEN_BRIGHT_WAKE_LOCK
                | PowerManager.ACQUIRE_CAUSES_WAKEUP, "telefon:wake");
        wl.acquire(3000);
    }

    private String ekranGoruntusu() throws Exception {
        final CountDownLatch bitti = new CountDownLatch(1);
        final Object[] sonuc = new Object[1];
        takeScreenshot(Display.DEFAULT_DISPLAY, getMainExecutor(), new TakeScreenshotCallback() {
            @Override public void onSuccess(ScreenshotResult s) {
                Bitmap hw = Bitmap.wrapHardwareBuffer(s.getHardwareBuffer(), s.getColorSpace());
                sonuc[0] = hw == null ? null : hw.copy(Bitmap.Config.ARGB_8888, false);
                s.getHardwareBuffer().close();
                bitti.countDown();
            }
            @Override public void onFailure(int kod) { sonuc[0] = "hata kodu " + kod; bitti.countDown(); }
        });
        if (!bitti.await(10, TimeUnit.SECONDS)) throw new Exception("ekran görüntüsü zaman aşımı");
        if (!(sonuc[0] instanceof Bitmap)) throw new Exception("ekran görüntüsü alınamadı: " + sonuc[0]);
        Bitmap bmp = (Bitmap) sonuc[0];
        int w = bmp.getWidth(), h = bmp.getHeight();
        if (w > 720) { bmp = Bitmap.createScaledBitmap(bmp, 720, h * 720 / w, true); }
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        bmp.compress(Bitmap.CompressFormat.JPEG, 60, o);
        return Base64.encodeToString(o.toByteArray(), Base64.NO_WRAP);
    }
}
