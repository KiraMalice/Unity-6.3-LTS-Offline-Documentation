---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-repackUnderutilizedLightmaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-repackUnderutilizedLightmaps.html"
source_sha256: eae295d18fe66b25488709237614ca7311bbea7a9f8e059017e0657a795d9784
---

# [LightingSettings](LightingSettings.md).repackUnderutilizedLightmaps

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool repackUnderutilizedLightmaps;
```

### Description

When enabled, Unity attempts to repack lightmaps that are mostly empty at a lower resolution.

Enabling this setting may produce lightmap layouts that use less memory, but will increase the time taken to calculate lightmap packing, and may also increase the number of lightmaps.  
  
This setting only has an effect when using [LightingSettings.LightmapPackingMethod.XAtlas](LightingSettings.LightmapPackingMethod.XAtlas.md).  
  
Additional resources: [LightingSettings.lightmapPackingMethod](LightingSettings-lightmapPackingMethod.md), [LightingSettings.lightmapPackingMode](LightingSettings-lightmapPackingMode.md).
