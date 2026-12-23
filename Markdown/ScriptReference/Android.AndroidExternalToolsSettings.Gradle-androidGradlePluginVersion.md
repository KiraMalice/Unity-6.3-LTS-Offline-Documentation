---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidExternalToolsSettings.Gradle-androidGradlePluginVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidExternalToolsSettings.Gradle-androidGradlePluginVersion.html"
source_sha256: b0a7b531b92dbfff00913ce8aece3d4ca21873837bf94aa776aa95e4a00b033f
---

# [AndroidExternalToolsSettings.Gradle](Android.AndroidExternalToolsSettings.Gradle.md).androidGradlePluginVersion

## Declaration

```csharp
public static string androidGradlePluginVersion;
```

### Description

Version of the Android Gradle Plugin (AGP) used for building Android applications.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;

public class GradlePluginVersionManager
{
    [MenuItem("Build/Get Android Gradle Plugin Version")]
    public static void GetAndroidGradlePluginVersion()
    {
        // Retrieve the current version of the Android Gradle Plugin (AGP)
        string currentVersion = AndroidExternalToolsSettings.Gradle.androidGradlePluginVersion;

        // Log the currently configured version
        Debug.Log($"Current Android Gradle Plugin Version: {currentVersion}");
    }
}
```
