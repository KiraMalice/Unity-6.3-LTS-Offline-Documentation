---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteRenderer-drawMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteRenderer-drawMode.html"
source_sha256: c6c6a868c5718860b2266f58b62ae4d7a9a3c709317df27f7b637c03118238e6
---

# [SpriteRenderer](SpriteRenderer.md).drawMode

## Declaration

```csharp
public SpriteDrawMode drawMode;
```

### Description

The current draw mode of the Sprite Renderer.

When the drawMode is set to [SpriteDrawMode.Sliced](SpriteDrawMode.Sliced.md) or [SpriteDrawMode.Tiled](SpriteDrawMode.Tiled.md), the SpriteRenderer
will render the sprite as a 9-slice image.  
  
 ![](../../StaticFiles/ScriptRefImages/9-slice-grid.png)
A 9-Slice image is where an image is divided into 9 portion.  
  
 The A, C, G and I section sizes will not be affected by the dimension of set by [SpriteRenderer.size](SpriteRenderer-size.md).  
  
 The B and H section will be repeated horizontally.  
  
 The D and F section will be repeated vertically.  
  
 The E section will be stretched or repeated both horizontally or vertically.  
  
 When set to [SpriteDrawMode.Sliced](SpriteDrawMode.Sliced.md), the B, D, E, F, H section will be stretched to fit the dimension
![](../../StaticFiles/ScriptRefImages/9-slice-sliced-mode.png)  
  
 When set to [SpriteDrawMode.Tiled](SpriteDrawMode.Tiled.md), the B, D, E, F, H section will be repeated to fit the dimension
![](../../StaticFiles/ScriptRefImages/9-slice-tiled-mode.png)
