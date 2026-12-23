---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-realtimeLightmapScaleOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-realtimeLightmapScaleOffset.html"
source_sha256: 4e747461eda0a7fd422defe971fdcf63fd056d68362b2603d024147e64554750
---

# [Renderer](Renderer.md).realtimeLightmapScaleOffset

## Declaration

```csharp
public Vector4 realtimeLightmapScaleOffset;
```

### Description

The UV scale & offset used for a real-time lightmap.

Same as [lightmapScaleOffset](Renderer-lightmapScaleOffset.md), but for real-time lightmaps.  
  
A real-time lightmap is a texture atlas and multiple Renderers can use different portions of the same lightmap.  
  
The vector's x and y refer to UV scale, while z and w refer to UV offset.  
  
Note: this property is only serialized when building the player. In all the other cases it's the responsibility of the Unity lightmapping system (or a custom script that brings external lightmapping data) to set it when the Scene loads or playmode is entered.  
  
Additional resources: [LightmapSettings](LightmapSettings.md) class, [lightmapScaleOffset](Renderer-lightmapScaleOffset.md) property, [ShaderLab properties](../Manual/SL-Properties.md).
