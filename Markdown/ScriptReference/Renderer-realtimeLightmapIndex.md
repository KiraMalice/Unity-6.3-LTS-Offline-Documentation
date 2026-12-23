---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-realtimeLightmapIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-realtimeLightmapIndex.html"
source_sha256: b7f33bdfa375b6e1e5cf70f3f7df52c6ebc8456844471c8136255cadb0477137
---

# [Renderer](Renderer.md).realtimeLightmapIndex

## Declaration

```csharp
public int realtimeLightmapIndex;
```

### Description

The index of the real-time lightmap applied to this renderer.

A value of -1 (0xFFFF) means no lightmap has been assigned, which is the default. A value of 0xFFFE is internally used for objects that have their scale in lightmap set to 0; they affect lightmaps, but don't have a lightmap assigned themselves.
The index is 16 bits internally and can't be larger than 65533 (0xFFFD).  
  
Note: this property is only serialized when building the player. In all the other cases it's the responsibility of the Unity lightmapping system (or a custom script that brings external lightmapping data) to set it when the Scene loads or playmode is entered.  
  
A lightmap is a texture atlas and multiple Renderers can use different portions of the same lightmap.  
  
Additional resources: [LightmapSettings](LightmapSettings.md) class, [lightmapIndex](Renderer-lightmapIndex.md), [lightmapScaleOffset](Renderer-lightmapScaleOffset.md) property, [ShaderLab properties](../Manual/SL-Properties.md).
