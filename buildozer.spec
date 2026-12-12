[app]
title = Neon Game Hub
package.name = neondodger
package.domain = com.anilkumar
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ogg
version = 1.0
requirements = python3,kivy
icon.filename = %(source.dir)s/icon.png
orientation = portrait
fullscreen = 1

android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 1
