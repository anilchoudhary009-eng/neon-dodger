[app]
title = Neon Dodger
package.name = neondodger
package.domain = com.anilkumar
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav,ogg
version = 1.0
requirements = python3,kivy,charset-normalizer==3.3.2
icon.filename = %(source.dir)s/icon.png
orientation = portrait
fullscreen = 1
android.archs = arm64-v8a
android.api = 33
android.minapi = 24
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
