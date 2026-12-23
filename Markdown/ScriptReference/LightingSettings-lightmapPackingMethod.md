---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-lightmapPackingMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-lightmapPackingMethod.html"
source_sha256: 436e07af0e9c95f283adedda21fdbadd1e7a61497925055f9296ba22dcb511be
---

# [LightingSettings](LightingSettings.md).lightmapPackingMethod

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public LightingSettings.LightmapPackingMethod lightmapPackingMethod;
```

### Description

The algorithm used to pack UV charts into lightmaps.

[LightingSettings.LightmapPackingMethod.XAtlas](LightingSettings.LightmapPackingMethod.XAtlas.md) is slightly slower than [LightingSettings.LightmapPackingMethod.Unity](LightingSettings.LightmapPackingMethod.Unity.md), but produces better results.  
  
Use [LightingSettings.LightmapPackingMethod.Unity](LightingSettings.LightmapPackingMethod.Unity.md) for compatability with older versions of Unity.  
  
Additional resources: [LightingSettings.lightmapPackingMode](LightingSettings-lightmapPackingMode.md).
