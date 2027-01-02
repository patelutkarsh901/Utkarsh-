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
android.permissions = INTERNET,RECORD_AUDIO,CAMERA,CALL_PHONE,READ_CONTACTS,QUERY_ALL_PACKAGES,FOREGROUND_SERVICE,FOREGROUND_SERVICE_MICROPHONE,POST_NOTIFICATIONS,\
WAKE_LOCK,SYSTEM_ALERT_WINDOW,SEND_SMS,SYSTEM_ALERT_WINDOW
android.api = 34
android.minapi = 24
android.build_tools_version = 34.0.0
android.archs = arm64-v8a
android.accept_sdk_license = True
android.ndk = 26b
services = jarvis:service.py:foreground:sticky:foregroundServiceType=microphone\
floating:%(source.dir)s/features/floating.py
p4a.branch = develop
android.resizable = 1

[buildozer]
log_level = 2
warn_on_root = 1
