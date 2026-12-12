[app]

title = Neon Dodger
package.name = neondodger
package.domain = com.neondodger

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf,ogg,wav
source.exclude_dirs = .git,.github,.buildozer,bin

version = 1.0

requirements = python3,kivy
p4a.branch = develop

orientation = portrait
fullscreen = 1

# Android / Google Play target
android.api = 36
android.minapi = 24
android.ndk = 29
android.archs = arm64-v8a, armeabi-v7a

android.allow_backup = False
android.accept_sdk_license = True
android.permissions = INTERNET

# App icon (the icon.png file is in the project root)
icon.filename = %(source.dir)s/icon.png

[buildozer]
log_level = 2
warn_on_root = 1
