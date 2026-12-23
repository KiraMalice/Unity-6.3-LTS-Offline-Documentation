---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-lightmapScaleOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-lightmapScaleOffset.html"
source_sha256: 06ec156733ed51d9f0cc7b6be44815e62d1887a22c6c34657a65d822edfd36f0
---

# [Renderer](Renderer.md).lightmapScaleOffset

## Declaration

```csharp
public Vector4 lightmapScaleOffset;
```

### Description

The UV scale & offset used for a lightmap.

A lightmap is a texture atlas and multiple Renderers can use different portions of the same lightmap.  
  
The vector's x and y refer to UV scale, while z and w refer to UV offset.  
  
Note: this property is only serialized when building the player. In all the other cases it's the responsibility of the Unity lightmapping system (or a custom script that brings external lightmapping data) to set it when the Scene loads or playmode is entered.  
  
Additional resources: [LightmapSettings](LightmapSettings.md) class, [lightmapIndex](Renderer-lightmapIndex.md) property, [ShaderLab properties](../Manual/SL-Properties.md).
