[app]

title = Guess 33
package.name = guess33
package.domain = org.guess33
version = 1.0

source.dir = .
source.include_exts = py,png,jpg,jpeg,wav,mp3

requirements = python3,kivy

orientation = portrait
fullscreen = 1

android.sdk_path = /usr/local/lib/android/sdk
android.api = 35
android.minapi = 24
android.archs = arm64-v8a,armeabi-v7a

[buildozer]

log_level = 2
warn_on_root = 0
