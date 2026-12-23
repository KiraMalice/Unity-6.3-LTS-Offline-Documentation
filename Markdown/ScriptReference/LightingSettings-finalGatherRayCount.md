---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-finalGatherRayCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-finalGatherRayCount.html"
source_sha256: a5929d82665fa92c6e12a5872f7ecd36a259a434845ed995dd50c3870dcf1fd0
---

**Removed**

# [LightingSettings](LightingSettings.md).finalGatherRayCount

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public float finalGatherRayCount;
```

### Description

Controls the number of rays emitted for every final gather point. A final gather point is a lightmap texel in the final, composited lightmap. (Editor only).

Final gather fires additional rays from the position of final lightmap texels before compositing with Enlighten Realtime Global Illumination’s lower resolution indirect lightmap. This can improve effects such as indirect shadowing and mitigate potential light leaks. When enabled, visual quality is improved at the cost of additional time required to bake the lighting.  
  
Setting for LightingSettings.Lightmapper.Enlighten.  
  
Additional resources: LightingSettings.finalGather, LightingSettings.finalGatherFiltering.
