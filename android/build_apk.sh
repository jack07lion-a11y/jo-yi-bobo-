#!/bin/sh
# Builds a signed, installable APK of the game (offline WebView wrapper).
# Needs: openjdk, aapt, dalvik-exchange (dx), zipalign, apksigner, android-sdk-platform-23 (apt packages).
# Output: android/out/joyi-bobo-ep1.apk
set -e
cd "$(dirname "$0")"
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
OUT=out; rm -rf $OUT build; mkdir -p $OUT build/classes build/gen build/assets
cp -r ../ep1/web/. build/assets/
find build/assets -name '__pycache__' -prune -exec rm -rf {} +
aapt package -f -M AndroidManifest.xml -S res -A build/assets -I $AJ -J build/gen \
  --min-sdk-version 21 --target-sdk-version 34 --version-code 1 --version-name 1.0 \
  -0 mp4 -0 mp3 -F build/base.apk
javac -nowarn -source 8 -target 8 -bootclasspath $AJ -d build/classes -sourcepath src $(find src build/gen -name '*.java') 2>&1 | grep -v "^Note\|warning" || true
dalvik-exchange --dex --min-sdk-version=21 --output=build/classes.dex build/classes
cp build/base.apk build/withdex.apk
( cd build && aapt add -f withdex.apk classes.dex >/dev/null )
zipalign -f -p 4 build/withdex.apk build/aligned.apk
[ -f joyibobo.keystore ] || keytool -genkeypair -keystore joyibobo.keystore -alias joyibobo -keyalg RSA -keysize 2048 \
  -validity 36500 -storepass joyibobo -keypass joyibobo -dname "CN=Jasurbek Xoliqulov Game Industry, O=Jasurbek Xoliqulov Game Industry, C=TJ" 2>/dev/null
apksigner sign --ks joyibobo.keystore --ks-key-alias joyibobo --ks-pass pass:joyibobo --key-pass pass:joyibobo \
  --out $OUT/joyi-bobo-ep1.apk build/aligned.apk
apksigner verify --verbose $OUT/joyi-bobo-ep1.apk | head -5
ls -la $OUT
