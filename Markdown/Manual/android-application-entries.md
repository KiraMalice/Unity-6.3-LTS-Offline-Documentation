---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/android-application-entries.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/android-application-entries.html"
source_sha256: d128c1f0ae4c1350711da7da463dd4a604280e0c0f8ed37d8b57d78941c11b2a
---

# Android application entry points

The application entry point fundamentally defines how Android runs your application. It defines aspects such as the type of game loop thread your application runs on and the implementation of lifecycle events, input events, and the onscreen keyboard. Each application entry point has distinct purpose, benefits, and limitations. Refer to the following sections to evaluate these factors and select the entry point that best fits your application requirements.

For more information on application entry points, refer to [Activity](https://developer.android.com/reference/android/app/Activity), [GameActivity](https://developer.android.com/games/agdk/game-activity), and [Service](https://developer.android.com/guide/components/services).

| **Topic** | **Description** |
| --- | --- |
| **[The Activity application entry point](android-application-entries-activity.md)** | Understand the Activity application entry point so you can determine whether it’s the most appropriate one for your application. |
| **[The GameActivity application entry point](android-application-entries-game-activity.md)** | Understand the GameActivity application entry point so you can determine whether it’s the most appropriate one for your application. |
| **[Set the application entry point for your Android application](android-application-entries-set.md)** | Choose which application entry point to use for your Android application. |

## Additional resources

- [Android App Manifest](android-manifest.md)
- [GameActivity requirements and compatibility](android-application-entries-game-activity-requirements.md)
