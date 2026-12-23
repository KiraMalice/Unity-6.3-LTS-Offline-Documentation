---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.GenerateAtlasAndFillUVs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.GenerateAtlasAndFillUVs.html"
source_sha256: 33bc39f8f118dac6d1892228cf128160f34085730dac53440e74ac57692c0b80
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).GenerateAtlasAndFillUVs

## Declaration

```csharp
public static Unity.VectorGraphics.VectorUtils.TextureAtlas GenerateAtlasAndFillUVs(IEnumerable<Geometry> geoms,
uint rasterSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The list of Geometry objects, probably created with TessellateNodeHierarchy |
| rasterSize | Maximum size of the generated texture |

### Returns

**TextureAtlas**
The generated texture atlas

### Description

Generates a Texture2D atlas containing the textures and gradients for the vector geometry, and fill the UVs of the geometry.
