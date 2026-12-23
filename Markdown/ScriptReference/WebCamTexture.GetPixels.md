---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture.GetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture.GetPixels.html"
source_sha256: e9d1b75f281180cdbcee5fff3c6507ec2b0a8f92e5c1e23d0781dfcb0ddafc29
---

# [WebCamTexture](WebCamTexture.md).GetPixels

## Declaration

```csharp
public Color[] GetPixels();
```

### Returns

**Color[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for a mipmap level as [Color](Color.md) structs.

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The array contains the pixels row by row, starting at the bottom left of the texture. The size of the array is the width × height of the texture.   
  
Each pixel is a [Color](Color.md) struct.  
  
A single call to `GetPixels` is usually faster than multiple calls to [GetPixel](WebCamTexture.GetPixel.md), especially for large textures. If a lower-precision representation is acceptable, [GetPixels32](WebCamTexture.GetPixels32.md) is faster and uses less memory because it does not perform integer-to-float conversions.  
  
If `GetPixels` fails, Unity throws an exception. `GetPixels` might fail if the array contains too much data.  
  
**Note:** For depth data based WebCamTexture instances, this method returns an array of the depth values via [Color.r](Color-r.md) property. Additional resources: [WebCamTexture.isDepth](WebCamTexture-isDepth.md).

---

## Declaration

```csharp
public Color[] GetPixels(int x,
int y,
int blockWidth,
int blockHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The starting x position of the section to fetch. |
| y | The starting y position of the section to fetch. |
| blockWidth | The width of the section to fetch. |
| blockHeight | The height of the section to fetch. |

### Returns

**Color[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for part of the texture as [Color](Color.md) structs.

This version of `GetPixels` returns part of the texture instead of the whole texture.  
  
**Note:** For depth data based WebCamTexture instances, this method returns an array of the depth values via [Color.r](Color-r.md) property. Additional resources: [WebCamTexture.isDepth](WebCamTexture-isDepth.md).
