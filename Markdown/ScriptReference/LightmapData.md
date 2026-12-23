---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapData.html"
source_sha256: ebf5c025a468d30b18546f5f8a29d2539c44d1546070e77bac60e8d11bc68373
---

# LightmapData

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Data of a lightmap.

A Scene can have several lightmaps stored in it, and [Renderer](Renderer.md) components can use those
lightmaps. This makes it possible to use the same material on multiple objects, while
each object can refer to a different lightmap or different portion of the same lightmap.  
  
You must set the following properties or Unity might render objects incorrectly:

- `lightmapDir` if you use [LightmapsMode.CombinedDirectional](LightmapsMode.CombinedDirectional.md).
- `shadowMask` if you use [MixedLightingMode.Shadowmask](MixedLightingMode.Shadowmask.md).

Additional resources: [LightmapSettings](LightmapSettings.md) class, [Renderer.lightmapIndex](Renderer-lightmapIndex.md)

### Properties

| Property | Description |
| --- | --- |
| [lightmapColor](LightmapData-lightmapColor.md) | Lightmap storing color of incoming light. |
| [lightmapDir](LightmapData-lightmapDir.md) | Lightmap storing dominant direction of incoming light. |
| [shadowMask](LightmapData-shadowMask.md) | Texture storing occlusion mask per light (ShadowMask, up to four lights). |
