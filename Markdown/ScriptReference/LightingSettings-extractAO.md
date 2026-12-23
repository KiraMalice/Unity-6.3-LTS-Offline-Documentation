---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-extractAO.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-extractAO.html"
source_sha256: 15ac350463f2050f252cba6deb06077ded995b77e17472370e8ae82dbf30580c
---

# [LightingSettings](LightingSettings.md).extractAO

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool extractAO;
```

### Description

Whether the Progressive Lightmapper extracts Ambient Occlusion to a separate lightmap. (Editor only).

When this is set to `true`, Unity saves the filtered Ambient Occlusion (AO) texture to disk as a separate lightmap, in addition to applying it to the regular lightmaps. When this is set to `false`, Unity does not save the filtered AO texture to disk separately.  
  
Use this if you need to access the AO data separately.  
  
Note that the values from [aoExponentDirect](LightingSettings-aoExponentDirect.md) and [aoExponentIndirect](LightingSettings-aoExponentIndirect.md) are not applied; instead, the default values are used. The resulting lightmap is saved to disk in the same location as the other lightmaps.  
  
This only works when [autoGenerate](LightingSettings-autoGenerate.md) is set to `false`, and [ao](LightingSettings-ao.md) is set to `true`.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), [trainingDataDestination](LightingSettings-trainingDataDestination.md).
