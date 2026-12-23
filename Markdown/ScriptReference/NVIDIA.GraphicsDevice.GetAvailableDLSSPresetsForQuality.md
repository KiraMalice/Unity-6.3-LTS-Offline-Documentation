---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.GetAvailableDLSSPresetsForQuality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.GetAvailableDLSSPresetsForQuality.html"
source_sha256: aab03283821efc71b8e185c080fabeafb223fa9350609e8291e8aaf91a7ffc6a
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).GetAvailableDLSSPresetsForQuality

## Declaration

```csharp
public static uint GetAvailableDLSSPresetsForQuality(NVIDIA.DLSSQuality perfQuality);
```

### Parameters

| Parameter | Description |
| --- | --- |
| perfQuality | DLSS quality mode. |

### Returns

**uint**
Returns a bit mask of DLSSPreset enums.

### Description

Gets a bit mask of available presets for the given DLSSQuality.
