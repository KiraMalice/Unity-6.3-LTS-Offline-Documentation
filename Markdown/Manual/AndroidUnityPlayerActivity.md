---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AndroidUnityPlayerActivity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AndroidUnityPlayerActivity.html"
source_sha256: e03f2342ca84cfb674d0e9771888011bec85043b8304871aab4e98ca1ce78f0f
---

# Extend the default Unity activity

The `UnityPlayerActivity` of a Unity Android application is responsible for basic interactions between the Android operating system and the application. You can use plug-ins to create your own [Activity](https://developer.android.com/reference/android/app/Activity.html) that extends and overrides Unity’s default `UnityPlayerActivity`.

**Notes**:

- If you’re creating a custom activity with GameActivity application entry point, you need to extend the `UnityPlayerGameActivity` class.
- `UnityPlayerActivity` and `UnityPlayerGameActivity` use the `UnityPlayerForActivityOrService` and `UnityPlayerForGameActivity` bridge classes respectively. Unity splits these bridge classes from the `UnityPlayer` Java class. To create a custom activity, extend `UnityPlayerActivity` or `UnityPlayerGameActivity` and not the bridge classes. If your activity code references the `UnityPlayer` class directly, rename it to the relevant bridge class to avoid compile errors.

| **Topic** | **Description** |
| --- | --- |
| [Create a custom activity](android-custom-activity.md) | Extend the default Unity activity to control interactions between Unity and Android. |
| [Specify Android Player command-line arguments](android-custom-activity-command-line.md) | Specify startup command-line arguments to pass to Unity. |

## Additional resources

- [Android plug-ins](PluginsForAndroid.md)
