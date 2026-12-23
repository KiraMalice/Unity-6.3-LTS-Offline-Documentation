---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-application-entries-activity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-application-entries-activity.html"
source_sha256: 531d26a1fe3034bde794cc40cf7933fa90ccaa7e23bf441f625422c3b21259c2
---

# The Activity application entry point

[Activity](https://developer.android.com/reference/android/app/Activity) was originally the only application entry point that Unity supported and because of this it’s highly stable in the majority of scenarios.

This application entry point is appropriate to use in the following scenarios:

- Your project uses [plug-ins](PluginsForAndroid.md) that must run on a Java thread. For more information, refer to [Plug-in compatibility](android-application-entries-activity-requirements.md#plug-in-compatibility).
- You’re upgrading an old project that already uses the Activity application entry point.

If these scenarios don’t apply to your project, the [GameActivity application entry point](android-application-entries-game-activity.md) is a more appropriate application entry point. Among other benefits, Unity’s implementation of GameActivity gives you more control over the interaction between Android and your application.

| **Topic** | **Description** |
| --- | --- |
| **[Activity requirements and compatibility](android-application-entries-activity-requirements.md)** | Understand the characteristics and compatibility of the Activity application entry point. |
| **[Extend the default Unity activity](AndroidUnityPlayerActivity.md)** | Override basic interactions between the Android operating system and the Unity Android application. |

## Additional resources

- [Set the application entry point for your Android application](android-application-entries-set.md)
