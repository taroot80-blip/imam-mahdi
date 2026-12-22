package com.almaateeq.mastoor;

import android.app.Activity;
import android.view.View;
import android.widget.FrameLayout;

/**
 * نسخة بلا إعلانات (1.2.2): بديل صامت لمدير الإعلانات، لا يحمّل AdMob ولا يطلب أي إعلان.
 * نسخة الإعلانات الكاملة باقية في فرع ads لتُعاد حين يقرّر صاحب التطبيق تفعيلها.
 */
public final class AdsManager {
    private final FrameLayout bannerHolder;

    public AdsManager(Activity act, FrameLayout bannerHolder) {
        this.bannerHolder = bannerHolder;
    }

    public void start() { bannerHolder.setVisibility(View.GONE); }
    public void maybeShowInterstitial() { }
    public void setSuppressed(boolean s) { }
    public void resume() { }
    public void pause() { }
    public void destroy() { }
}
