---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-bakedLightmapTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-bakedLightmapTag.html"
source_sha256: ef1516d88506e710f4b29ef03b9692286a3f10ba61615bbfb0d654f612714132
---

# [LightmapParameters](LightmapParameters.md).bakedLightmapTag

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public int bakedLightmapTag;
```

### Description

BakedLightmapTag is an integer that affects the assignment to baked lightmaps. Objects with different values for bakedLightmapTag are guaranteed to not be assigned to the same lightmap even if the other baking parameters are the same.
