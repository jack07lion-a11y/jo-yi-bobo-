package com.jasurbek.joyibobo;

import android.app.Activity;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/** Runs the game (static files in assets/) inside a full-screen WebView, fully offline. */
public class MainActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private WebView web;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        try { // display cutout: let the game use the whole screen (API 28+)
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.getClass().getField("layoutInDisplayCutoutMode").setInt(lp, 1);
            getWindow().setAttributes(lp);
        } catch (Throwable t) { }
        web = new WebView(this);
        web.setBackgroundColor(Color.BLACK);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(false);
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                if (!HOST.equals(r.getUrl().getHost())) return null;
                return serve(r);
            }
        });
        setContentView(web);
        web.loadUrl("https://" + HOST + "/index.html");
        immersive();
    }

    private void immersive() {
        getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY);
    }

    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) immersive(); }
    @Override protected void onPause() { super.onPause(); web.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); immersive(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }

    private static final Map<String, String> MIME = new HashMap<>();
    static {
        MIME.put("html", "text/html"); MIME.put("js", "text/javascript"); MIME.put("json", "application/json");
        MIME.put("png", "image/png"); MIME.put("mp3", "audio/mpeg"); MIME.put("mp4", "video/mp4");
        MIME.put("css", "text/css"); MIME.put("wav", "audio/wav"); MIME.put("ogg", "audio/ogg");
    }

    private WebResourceResponse serve(WebResourceRequest r) {
        String path = r.getUrl().getPath();
        if (path == null || path.equals("/")) path = "/index.html";
        path = path.substring(1);
        String ext = path.substring(path.lastIndexOf('.') + 1).toLowerCase();
        String mime = MIME.containsKey(ext) ? MIME.get(ext) : "application/octet-stream";
        try {
            Map<String, String> h = new HashMap<>();
            h.put("Access-Control-Allow-Origin", "*");
            h.put("Accept-Ranges", "bytes");
            String range = r.getRequestHeaders() == null ? null : r.getRequestHeaders().get("Range");
            if (range != null && range.startsWith("bytes=")) {
                AssetFileDescriptor fd = getAssets().openFd(path); // media is stored uncompressed
                long len = fd.getLength();
                String[] p = range.substring(6).split("-", 2);
                long a = p[0].isEmpty() ? 0 : Long.parseLong(p[0]);
                long e = (p.length < 2 || p[1].isEmpty()) ? len - 1 : Math.min(len - 1, Long.parseLong(p[1]));
                fd.close();
                InputStream in = getAssets().open(path);
                long sk = a; while (sk > 0) { long n = in.skip(sk); if (n <= 0) break; sk -= n; }
                h.put("Content-Range", "bytes " + a + "-" + e + "/" + len);
                h.put("Content-Length", String.valueOf(e - a + 1));
                return new WebResourceResponse(mime, null, 206, "Partial Content", h, new Limited(in, e - a + 1));
            }
            InputStream in = getAssets().open(path);
            return new WebResourceResponse(mime, null, 200, "OK", h, in);
        } catch (Exception ex) {
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(),
                new ByteArrayInputStream(new byte[0]));
        }
    }

    private static class Limited extends InputStream {
        private final InputStream in; private long left;
        Limited(InputStream in, long n) { this.in = in; left = n; }
        @Override public int read() throws IOException { if (left <= 0) return -1; int c = in.read(); if (c >= 0) left--; return c; }
        @Override public int read(byte[] b, int o, int l) throws IOException {
            if (left <= 0) return -1; int n = in.read(b, o, (int) Math.min(l, left)); if (n > 0) left -= n; return n; }
        @Override public void close() throws IOException { in.close(); }
    }
}
