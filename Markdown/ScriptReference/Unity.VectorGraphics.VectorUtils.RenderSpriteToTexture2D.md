---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.RenderSpriteToTexture2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.RenderSpriteToTexture2D.html"
source_sha256: 440ed18134a0a1689bbd39c5a7e3b75f19654dc92a1444ea852fae9b11fc7a0a
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).RenderSpriteToTexture2D

## Declaration

```csharp
public static Texture2D RenderSpriteToTexture2D(Sprite sprite,
int width,
int height,
Material mat,
int antiAliasing,
bool expandEdges);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | The sprite to render |
| width | The desired width of the resulting texture |
| height | The desired height of the resulting texture |
| mat | The material used to render the sprite |
| antiAliasing | The number of samples per pixel for anti-aliasing |
| expandEdges | When true, expand the edges to avoid a dark banding effect caused by filtering. This is slower to render and uses more graphics memory. |

### Returns

**Texture2D**
A Texture2D object containing the rendered vector sprite

### Description

Renders a vector sprite to Texture2D.
