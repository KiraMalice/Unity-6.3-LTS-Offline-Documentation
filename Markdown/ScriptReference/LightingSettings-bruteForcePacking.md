---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-bruteForcePacking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-bruteForcePacking.html"
source_sha256: 1c20519270bd2cd0115ea15407722c7446672512b73374e8f390a418519422e4
---

# [LightingSettings](LightingSettings.md).bruteForcePacking

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool bruteForcePacking;
```

### Description

Whether to exhaustively check every possible lightmap layout when packing lightmaps.

Enabling this may significantly increase the time taken to calculate lightmap packing, but it helps ensure that the most optimal possible packing will be used. Use with caution.  
  
This setting only has an effect when using [LightingSettings.LightmapPackingMethod.XAtlas](LightingSettings.LightmapPackingMethod.XAtlas.md).  
  
Additional resources: [LightingSettings.lightmapPackingMethod](LightingSettings-lightmapPackingMethod.md), [LightingSettings.lightmapPackingMode](LightingSettings-lightmapPackingMode.md).
