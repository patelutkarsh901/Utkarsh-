[app]
title = JARVIS AI
package.name = jarvisai
package.domain = org.jarvis
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,pyjnius,google-genai,pydantic,typing-extensions,anyio,sniffio,httpx,httpcore,h11,certifi,idna,requests,urllib3,charset-normalizer
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,RECORD_AUDIO,CAMERA,CALL_PHONE,READ_CONTACTS
android.api = 33
android.minapi = 24
android.archs = arm64-v8a,armeabi-v7a
android.accept_sdk_license = True
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/ndk
[buildozer]
log_level = 2
warn_on_root = 1
