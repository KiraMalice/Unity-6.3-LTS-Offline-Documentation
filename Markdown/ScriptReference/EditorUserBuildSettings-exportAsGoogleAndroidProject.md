---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-exportAsGoogleAndroidProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-exportAsGoogleAndroidProject.html"
source_sha256: 8683fcb299f39c861bbd43f43a36c0c2e976f2b9ce7839a329c644531c37a02a
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).exportAsGoogleAndroidProject

## Declaration

```csharp
public static bool exportAsGoogleAndroidProject;
```

### Description

Export Android Project for use with Android Studio/Gradle.

Best combined with Split Application Binary to ensure Streaming Assets are not compressed when building the final application. You can also set this property in the Unity Editor using the [Export Project](../Manual/android-build-settings.md) setting on the **Build Profiles** window for Android.
