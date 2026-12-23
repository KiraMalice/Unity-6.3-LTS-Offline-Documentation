---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-luxAtDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-luxAtDistance.html"
source_sha256: 100e43b58648dc4b7313ea356e5fdf59a6212cf0a4415d71f1399347156f61f5
---

# [Light](Light.md).luxAtDistance

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float luxAtDistance;
```

### Description

How far away to measure [LightUnit.Lux](Rendering.LightUnit.Lux.md) from.

Indicates the distance, in meters, where a surface should receive the amount of light equivalent to the provided number of [LightUnit.Lux](Rendering.LightUnit.Lux.md). Only relevant for lights with range attenuation & intensity measured in [LightUnit.Lux](Rendering.LightUnit.Lux.md). Only Scriptable Render Pipelines use this property; the built-in renderer does not support it.  
  
Additional resources: [LightUnit](Rendering.LightUnit.md), [Light component](../Manual/class-Light.md).
