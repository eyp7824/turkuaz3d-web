package com.turkuaz3d.telefon;

import android.app.Notification;
import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.LinkedList;

/** Gelen bildirimleri son 40 kayıt olarak hafızada tutar. */
public class NotifService extends NotificationListenerService {
    private static final LinkedList<JSONObject> SON = new LinkedList<>();

    @Override
    public void onNotificationPosted(StatusBarNotification sbn) {
        try {
            Notification n = sbn.getNotification();
            if (n == null || n.extras == null) return;
            JSONObject o = new JSONObject();
            o.put("uygulama", sbn.getPackageName());
            o.put("baslik", String.valueOf(n.extras.getCharSequence(Notification.EXTRA_TITLE)));
            o.put("metin", String.valueOf(n.extras.getCharSequence(Notification.EXTRA_TEXT)));
            o.put("zaman", sbn.getPostTime());
            synchronized (SON) {
                SON.addFirst(o);
                while (SON.size() > 40) SON.removeLast();
            }
        } catch (Exception ignored) { }
    }

    public static JSONArray son() {
        JSONArray a = new JSONArray();
        synchronized (SON) { for (JSONObject o : SON) a.put(o); }
        return a;
    }
}
