---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-finalGather.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-finalGather.html"
source_sha256: ddac03dfb1e7c94316c33964c7337b297ecbe72c228215f65480a7b2fe401fa6
---

**Removed**

# [LightingSettings](LightingSettings.md).finalGather

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool finalGather;
```

### Description

Specifies whether the final light bounce of the global illumination calculation is calculated at the same resolution as the baked lightmap. (Editor only).

Final gather fires additional rays from the position of final lightmap texels before compositing with Enlighten Realtime Global Illumination’s lower resolution indirect lightmap. This can improve the appearance of effects such as indirect shadowing and mitigate potential light leaks. However, this also increases the amount of time needed to bake lighting.  
  
Setting for LightingSettings.Lightmapper.Enlighten.  
  
Additional resources: LightingSettings.finalGatherFiltering, LightingSettings.finalGatherRayCount.
