---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidExternalToolsSettings.Gradle-stopDaemonsOnExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidExternalToolsSettings.Gradle-stopDaemonsOnExit.html"
source_sha256: 40876f4d39b4a98aaf0322a00e41550edfe4ecdd5dc11acc52c22696710c47ed
---

# [AndroidExternalToolsSettings.Gradle](Android.AndroidExternalToolsSettings.Gradle.md).stopDaemonsOnExit

## Declaration

```csharp
public static bool stopDaemonsOnExit;
```

### Description

Stops Gradle daemons when the Unity Editor exits.

This property is enabled by default and it might help to free up resources on your computer.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;

public class GradleDaemonManager
{
    [MenuItem("Build/Toggle Gradle Daemons Stop On Exit")]
    public static void ToggleStopDaemonsOnExit()
    {
        // Get the current state of the setting
        bool currentState = AndroidExternalToolsSettings.Gradle.stopDaemonsOnExit;

        // Toggle the setting to change its current state)
        AndroidExternalToolsSettings.Gradle.stopDaemonsOnExit = !currentState;

        // Log the result
        if (AndroidExternalToolsSettings.Gradle.stopDaemonsOnExit)
        {
            Debug.Log("Gradle Daemons will stop automatically when you exit the Editor.");
        }
        else
        {
            Debug.Log("Gradle Daemons will not stop automatically when you exit the Editor.");
        }
    }
}
```
