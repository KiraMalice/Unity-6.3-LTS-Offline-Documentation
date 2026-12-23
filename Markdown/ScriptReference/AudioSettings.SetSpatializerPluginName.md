---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSettings.SetSpatializerPluginName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSettings.SetSpatializerPluginName.html"
source_sha256: 63086aded39ada0ce8321ba0f0d279b1df51df01f812b8ef053afe5d82eb504c
---

# [AudioSettings](AudioSettings.md).SetSpatializerPluginName

[Switch to Manual](../Manual/class-AudioSettings.md "Go to AudioSettings Component in the Manual")

## Declaration

```csharp
public static void SetSpatializerPluginName(string pluginName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pluginName | The spatializer plugin name. |

### Description

Sets the spatializer plugin for all platform groups. If a null or empty string is passed in, the existing spatializer plugin will be cleared.

This is an Editor-only function. This function will throw an argument exception on an invalid plugin name.
