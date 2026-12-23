---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserBuildSettings-buildAppBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserBuildSettings-buildAppBundle.html"
source_sha256: 1a35357d13a40b76d52070e7a2022e743c3bec1445fb6aab5ddd25cf525df682
---

# [EditorUserBuildSettings](EditorUserBuildSettings.md).buildAppBundle

## Declaration

```csharp
public static bool buildAppBundle;
```

### Description

Set to true to build an Android App Bundle (aab file) instead of an apk. The default value is false.

This property is only applicable to builds for Google Play. You can also set this property in the Unity Editor using the [Build App Bundle](../Manual/android-build-settings.md) setting in the **Build Profiles** window for Android.  
  
When this property is true, the [PlayerSettings.Android.buildApkPerCpuArchitecture](PlayerSettings.Android-buildApkPerCpuArchitecture.md) property is ignored.
