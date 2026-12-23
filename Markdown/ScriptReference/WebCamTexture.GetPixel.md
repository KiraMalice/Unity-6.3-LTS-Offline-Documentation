---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture.GetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture.GetPixel.html"
source_sha256: 285b8a3686fe98b19e86a3b64bdc2ef34212fd3fdb2247c8df141bcfee98b255
---

# [WebCamTexture](WebCamTexture.md).GetPixel

## Declaration

```csharp
public Color GetPixel(int x,
int y);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to get. The range is `0` through the (texture width - 1). |
| y | The y coordinate of the pixel to get. The range is `0` through the (texture height - 1). |

### Returns

**Color**
The pixel color.

### Description

Gets the pixel color at coordinates (`x`, `y`).

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The lower left corner is (0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
If you need to get a large block of pixels, it might be faster to use [GetPixels](WebCamTexture.GetPixels.md).  
  
**Note:** For depth data based WebCamTexture instances, the depth value (distance in meters) can be accessed using the [Color.r](Color-r.md) property. Additional resources: [WebCamTexture.isDepth](WebCamTexture-isDepth.md).  
  
Additional resources: [GetPixels32](WebCamTexture.GetPixels32.md), [GetPixels](WebCamTexture.GetPixels.md).
