# Neon Dodger — GitHub Actions Android build

This folder contains your Kivy project plus a starter Buildozer configuration and
GitHub Actions workflow.

## Files
- `main.py` — your game code (kept unchanged)
- `icon.png`, `score.wav`, `gameover.wav` — game assets
- `buildozer.spec` — Android build settings
- `.github/workflows/android.yml` — builds a debug APK on GitHub Actions

## Build the APK
1. Create a new GitHub repository, for example `neon-dodger`.
2. Upload all files and folders from this project to the repository root.
   Make sure `.github/workflows/android.yml` is included.
3. Commit/push to the `main` branch.
4. In GitHub, open the repository's **Actions** tab.
5. Select **Build Neon Dodger APK** and click **Run workflow**, or wait for the
   first push workflow to start.
6. Open the completed workflow run. Under **Artifacts**, download
   `Neon-Dodger-debug-APK`.

The first build can take a long time because Android SDK/NDK and Python-for-Android
dependencies must be downloaded. If it fails, open the failed run, expand the
first red step, and share the last 50–100 lines of the log.

## Important package-name warning
The `buildozer.spec` above preserves the package identity from the spec text you
pasted: `com.neondodger.neondodger`.

A previously supplied WebIntoApp package archive identified its app package as
`com.anilkumar.neondodger`. These are different Android package IDs. If you
already created a Play Console app using the older ID, do not upload a build
with this new ID to that same listing. Tell me which package ID you intend to
use before making the release AAB.

## Release signing
This workflow intentionally builds a **debug APK only** for first testing.
Do not publish a debug APK. After it installs and runs correctly on your phone,
we can prepare a signed release AAB and configure the signing key safely using
GitHub Actions secrets. Never commit a `.jks`, keystore password, or signing
credentials to the repository.

## Compatibility note
The configuration uses the current Buildozer/python-for-android development
branch with Android API 36 and NDK 29, following the current Buildozer
installation guidance for Play Store-targeted builds. If upstream tooling changes,
the workflow may need adjustment.
