---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-application-entries-set.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-application-entries-set.html"
source_sha256: 7e5820201ac8b3243aeca07227716607f8d838146872939b34dbeaa5e0e280bd
---

# Set the application entry point for your Android application

You can control the application entry points through [Android Player Settings](class-PlayerSettingsAndroid.md). For development builds, you can use multiple application entry points to quickly compare functionality and performance between them. For release builds that you intend to publish, you must only select one application entry point. If you select more than one, Unity displays a warning message.

## Set the application entry point

To set which application entry points to use for your application:

1. Open [Android Player Settings](class-PlayerSettingsAndroid.md).
2. Go to **Other Settings** > **Configuration** > **Application Entry Point**.
3. In the **Application Entry Point** section, select which application entry points you want to use.

If you select more than one application entry point and then build or export your application, Unity generates multiple `activity` entries in the [Android App Manifest](android-manifest.md), one per application entry point.

If you open the project in Android Studio, you can specify which application entry point you want to run/debug in the [Run/Debug Configurations dialog](https://developer.android.com/studio/run/rundebugconfig#opening). Installing the built application on a device creates one icon per application entry point.

## Additional resources

- [The Activity application entry point](android-application-entries-activity.md)
- [The GameActivity application entry point](android-application-entries-game-activity.md)
