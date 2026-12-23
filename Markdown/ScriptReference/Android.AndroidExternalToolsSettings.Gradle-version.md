---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidExternalToolsSettings.Gradle-version.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidExternalToolsSettings.Gradle-version.html"
source_sha256: 340d767f3e162b69de5580c5dd6d77f6b3056603aeecb4f5f0cf7f973fc0815e
---

# [AndroidExternalToolsSettings.Gradle](Android.AndroidExternalToolsSettings.Gradle.md).version

## Declaration

```csharp
public static string version;
```

### Description

Version of Gradle used for building Android applications.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;

public class GradleVersionManager
{
    [MenuItem("Build/Get Gradle Version")]
    public static void GetGradleVersion()
    {
        // Retrieve the current version of Gradle used by Unity
        string currentVersion = AndroidExternalToolsSettings.Gradle.version;

        // Log the current Gradle version
        Debug.Log($"Current Gradle Version: {currentVersion}");
    }
}
```
