---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-indirectResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-indirectResolution.html"
source_sha256: 1661828d1a75d6bbe3cb9417722776727a86d596968239925ff9e4dc7d9948da
---

# [LightingSettings](LightingSettings.md).indirectResolution

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public float indirectResolution;
```

### Description

Defines the number of texels that Enlighten Realtime Global Illumination uses per world unit when calculating indirect lighting. (Editor only).

The default value is 2. Increasing this value can improve lightmap quality, but also increases bake times. Doubling this value causes the number of texels to quadruple, because the value refers to both the height and width of the lightmap. See the Occupied texels count in the statistics area at the bottom of the Lighting window.  
  
This setting affects the lower-resolution, indirect-only lightmaps that the Enlighten Realtime Global Illumination lightmapper generates. These lightmaps are compatible with both the Baked Global Illumination system and the Enlighten Realtime Global Illumination system.  
  
Note that when these indirect-only lightmaps are used with the Baked Global Illumination system, Unity composites them into the final lightmaps, along with the full-resolution direct and ambient occlusion lighting data. The resolution of the final lightmaps is controlled by the [LightingSettings.lightmapResolution](LightingSettings-lightmapResolution.md) property. Changing this value therefore does not affect the resolution of the final lightmaps, although it can affect the fidelity of the indirect-only data within them.  
  
When Unity serializes this `LightingSettings` object as a [Lighting Settings Asset](../Manual/class-LightingSettings.md), this property corresponds to the **Indirect Resolution** property in the Lighting Settings Asset Inspector.  
  
Additional resources: [Lighting Settings Asset](../Manual/class-LightingSettings.md), [LightingSettings.lightmapResolution](LightingSettings-lightmapResolution.md).
