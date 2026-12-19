[app]
title = Ses Indirici
package.name = sesindirici
package.domain = org.benimuygulamam
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3==3.11.6,kivy==2.3.0,yt-dlp,certifi,urllib3,requests,chardet,idna,brotli,mutagen,pycryptodomex,websockets
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
