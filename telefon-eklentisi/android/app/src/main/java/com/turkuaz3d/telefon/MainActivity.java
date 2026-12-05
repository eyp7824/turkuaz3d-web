package com.turkuaz3d.telefon;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.provider.Settings;
import android.text.InputType;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public class MainActivity extends Activity {
    static final String PREFS = "telefon";
    private TextView durum;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        SharedPreferences p = getSharedPreferences(PREFS, MODE_PRIVATE);
        int pad = (int) (16 * getResources().getDisplayMetrics().density);
        LinearLayout l = new LinearLayout(this);
        l.setOrientation(LinearLayout.VERTICAL);
        l.setPadding(pad, pad, pad, pad);

        TextView baslik = new TextView(this);
        baslik.setText("Telefon Köprüsü");
        baslik.setTextSize(24);
        l.addView(baslik);

        final EditText url = new EditText(this);
        url.setHint("Röle adresi (https://...workers.dev)");
        url.setInputType(InputType.TYPE_TEXT_VARIATION_URI);
        url.setText(p.getString("url", ""));
        l.addView(url);

        final EditText token = new EditText(this);
        token.setHint("Gizli anahtar (token)");
        token.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_PASSWORD);
        token.setText(p.getString("token", ""));
        l.addView(token);

        Button kaydet = new Button(this);
        kaydet.setText("1) Kaydet");
        kaydet.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) {
                getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                        .putString("url", url.getText().toString().trim().replaceAll("/+$", ""))
                        .putString("token", token.getText().toString().trim()).apply();
                guncelle();
            }
        });
        l.addView(kaydet);

        Button erisilebilirlik = new Button(this);
        erisilebilirlik.setText("2) Erişilebilirlik iznini aç (Telefon Köprüsü)");
        erisilebilirlik.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { startActivity(new Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS)); }
        });
        l.addView(erisilebilirlik);

        Button bildirim = new Button(this);
        bildirim.setText("3) Bildirim erişimini aç (bildirimleri okumak için)");
        bildirim.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { startActivity(new Intent("android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS")); }
        });
        l.addView(bildirim);

        durum = new TextView(this);
        durum.setPadding(0, pad, 0, 0);
        l.addView(durum);

        ScrollView sv = new ScrollView(this);
        sv.addView(l);
        setContentView(sv);
    }

    @Override
    protected void onResume() { super.onResume(); guncelle(); }

    private void guncelle() {
        SharedPreferences p = getSharedPreferences(PREFS, MODE_PRIVATE);
        boolean ayar = !p.getString("url", "").isEmpty() && !p.getString("token", "").isEmpty();
        durum.setText("Ayarlar: " + (ayar ? "kayıtlı" : "eksik")
                + "\nErişilebilirlik servisi: " + (PhoneService.calisiyor ? "ÇALIŞIYOR" : "kapalı")
                + "\nRöle bağlantısı: " + PhoneService.sonDurum);
    }
}
