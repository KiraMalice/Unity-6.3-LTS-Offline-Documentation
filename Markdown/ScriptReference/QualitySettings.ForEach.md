---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.ForEach.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.ForEach.html"
source_sha256: 01a11cb5498a5ff6778b0885a7d929367da8e7e1f88908a5894f5ea7ff22e3fa
---

# [QualitySettings](QualitySettings.md).ForEach

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static void ForEach(Unity.Android.Gradle.Manifest.Action callback);
```

## Declaration

```csharp
public static void ForEach(Action<int,string> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The callback to execute for each level. |

### Description

Executes the given [Action](Unity.Android.Gradle.Manifest.Action.md) for each Quality Level configured in [QualitySettings](QualitySettings.md).

This method iterates through the configured quality levels and invokes the callback for every one. When this method returns, the original quality level is restored.  
  
The following example adds a helper menu item that sets the Vsync Count setting on every quality level to "Don't Sync".

```csharp
using UnityEngine;
using UnityEditor;

public class ForEachQualityLevelExample
{
    [MenuItem("Tools/Disable Vsync for All Quality Levels")]
    static void DisableVsync()
    {
        QualitySettings.ForEach(() =>
        {
            QualitySettings.vSyncCount = 0;
        });
    }
}
```
