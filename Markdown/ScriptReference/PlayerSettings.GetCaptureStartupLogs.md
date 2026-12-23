---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetCaptureStartupLogs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetCaptureStartupLogs.html"
source_sha256: b1a377b4a2c35de326d7c4afc9edad7b80da7903a40b4af60d13165abe2422d6
---

# [PlayerSettings](PlayerSettings.md).GetCaptureStartupLogs

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool GetCaptureStartupLogs(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| namedBuildTarget | Named build target |

### Returns

**bool**
A boolean indicating whether the supplied NamedBuildTarget should capture startup logs

### Description

Returns whether a given build target is configured to capture startuplogs
