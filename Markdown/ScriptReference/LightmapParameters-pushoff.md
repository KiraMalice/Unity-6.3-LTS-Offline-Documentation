---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-pushoff.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-pushoff.html"
source_sha256: 2495afad1916de4f9c0afe1dbf20f80c9a3498eb916086d45beebbc104b3a768
---

# [LightmapParameters](LightmapParameters.md).pushoff

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public float pushoff;
```

### Description

The distance to offset the ray origin from the geometry when performing ray tracing, in modelling units. Unity applies the offset to all baked lighting: direct lighting, indirect lighting, environment lighting and ambient occlusion.

Changing the value of the offset can fix unwanted artifacts on faraway geometry that are the result of limited floating point precision. These artifacts resemble incorrect ambient occlusion or shadowing.  
  
The range of valid values is 0.0 - 1.0, inclusive.
