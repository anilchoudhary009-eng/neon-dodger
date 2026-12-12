
[app]

title = Neon Dodger
package.name = neondodger
package.domain = com.neondodger

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf,ogg,wav

version = 1.0

requirements = python3,kivy
android.ndk = 25b
p4a.branch = v2024.01.21

orientation = portrait
fullscreen = 1

# Android settings
android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a

android.allow_backup = False
android.accept_sdk_license = True

# Permissions
android.permissions = INTERNET

# Build settings
[buildozer]

log_level = 2
warn_on_root = 1
p4a.branch = v2024.01.21
