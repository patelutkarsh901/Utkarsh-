[app]
title = JARVIS AI
package.name = jarvisai
package.domain = org.jarvis
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,pyjnius,requests,urllib3,certifi,idna,charset-normalizer
icon.filename = icon.png
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,RECORD_AUDIO,CAMERA,CALL_PHONE,READ_CONTACTS,SYSTEM_ALERT_WINDOW,QUERY_ALL_PACKAGES
android.api = 34
android.minapi = 24
android.build_tools_version = 34.0.0
android.archs = arm64-v8a
android.accept_sdk_license = True
android.ndk = 26b
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
