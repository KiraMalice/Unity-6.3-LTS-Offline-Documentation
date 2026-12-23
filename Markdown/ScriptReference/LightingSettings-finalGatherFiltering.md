---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-finalGatherFiltering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-finalGatherFiltering.html"
source_sha256: 761b9300c743ff473ba74ec90527f9004cbaaaaacb88e52e93b84fa7043cb6c5
---

**Removed**

# [LightingSettings](LightingSettings.md).finalGatherFiltering

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool finalGatherFiltering;
```

### Description

Controls whether a denoising filter is applied to the final gather output.

Final gather fires additional rays from the position of final lightmap texels before compositing with Enlighten Realtime Global Illumination’s lower resolution indirect lightmap. This can improve effects such as indirect shadowing and mitigate potential light leaks. When enabled, visual quality is improved at the cost of additional time required to bake the lighting.  
  
Setting for LightingSettings.Lightmapper.Enlighten.  
  
Additional resources: LightingSettings.finalGather, LightingSettings.finalGatherRayCount.
