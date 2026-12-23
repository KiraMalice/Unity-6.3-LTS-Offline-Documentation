---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-blockAlignedPacking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-blockAlignedPacking.html"
source_sha256: bdb2a6a2c5910167d1a1d4a47bd483035c4eb161693a75d348af56a490fb9877
---

# [LightingSettings](LightingSettings.md).blockAlignedPacking

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool blockAlignedPacking;
```

### Description

Aligns UV charts in the lightmap to 4x4 texel boundaries.

Enabling this setting can mitigate artifacts caused by block texture compression but may reduce packing efficiency.  
  
This setting only has an effect when using [LightingSettings.LightmapPackingMethod.XAtlas](LightingSettings.LightmapPackingMethod.XAtlas.md).  
  
Additional resources: [LightingSettings.lightmapPackingMethod](LightingSettings-lightmapPackingMethod.md), [LightingSettings.lightmapPackingMode](LightingSettings-lightmapPackingMode.md).
