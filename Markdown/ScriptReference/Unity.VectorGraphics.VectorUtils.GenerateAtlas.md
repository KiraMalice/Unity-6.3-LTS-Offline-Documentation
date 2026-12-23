---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.GenerateAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.GenerateAtlas.html"
source_sha256: 8eb66779aaac42101e2d7c1fc57d776fffc2d26c97cd1db0885024d0e40815d6
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).GenerateAtlas

## Declaration

```csharp
public static Unity.VectorGraphics.VectorUtils.TextureAtlas GenerateAtlas(IEnumerable<Geometry> geoms,
uint rasterSize,
bool generatePOTTexture,
bool encodeSettings,
bool linear);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The list of Geometry objects, probably created with TessellateNodeHierarchy |
| rasterSize | Maximum size of the generated texture |
| generatePOTTexture | Resize the texture to the next power-of-two |
| encodeSettings | Encode the gradient settings inside the texture |
| linear | If true, the texture will be created in linear colorspace |

### Returns

**TextureAtlas**
The generated texture atlas

### Description

Generates a Texture2D atlas containing the textures and gradients for the vector geometry.
