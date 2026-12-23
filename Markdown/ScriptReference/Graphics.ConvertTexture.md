---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.ConvertTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.ConvertTexture.html"
source_sha256: e98ac8a753cefc0f6d5643eb6e816f9c07d2707474c998a41a631b82f56ff3ec
---

# [Graphics](Graphics.md).ConvertTexture

## Declaration

```csharp
public static bool ConvertTexture(Texture src,
Texture dst);
```

## Declaration

```csharp
public static bool ConvertTexture(Texture src,
int srcElement,
Texture dst,
int dstElement);
```

## Declaration

```csharp
public static bool ConvertTexture(Rendering.GraphicsTexture src,
Rendering.GraphicsTexture dst);
```

## Declaration

```csharp
public static bool ConvertTexture(Rendering.GraphicsTexture src,
int srcElement,
Rendering.GraphicsTexture dst,
int dstElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source texture. The [TextureDimension](Rendering.TextureDimension.md) must be Tex2D or Cube. |
| dst | The destination texture. The [TextureDimension](Rendering.TextureDimension.md) must be Tex2D, Tex2DArray, Cube, or CubeArray. The texture must also be uncompressed and correspond to a supported [RenderTextureFormat](RenderTextureFormat.md). |
| srcElement | The element in the source texture to copy from. Use [CubemapFace](CubemapFace.md) if `src` is a Cubemap. Set the value to `0` if `src` is a 2D texture. |
| dstElement | The element in the source texture to copy to. For example, the [CubemapFace](CubemapFace.md) in a Cubemap or the slice in a texture array. Set the value to `0` if `dst` is a 2D texture. |

### Returns

**bool**
`true` if the method succeeded.

### Description

Copies the pixel data from one texture, converts the data into a different format, and copies it into another texture.

This method converts and copies pixel data from one texture to another on the GPU.  
  
When you use `ConvertTexture`, Unity does the following:

1. Creates a temporary [RenderTexture](RenderTexture.md) that matches the size and format of the `dst` texture.
2. Uses [Graphics.Blit](Graphics.Blit.md) to copy from the `src` texture to the temporary render texture, and converts to the format of `dst`.
3. Uses [Graphics.CopyTexture](Graphics.CopyTexture.md) to copy from the temporary render texture to the `dst` texture.

This means it might be faster to convert the texture before you load it into Unity. Alternatively, if you can create `dst` as a render texture (or a graphics texture with [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) enabled), you can use [Graphics.Blit](Graphics.Blit.md) instead.  
  
You can use textures with different sizes for `src` and `dst`.  
  
`ConvertTexture` doesn't support the following conversions:

- Cubemap to Texture2D.
- Conversions that use render targets (RenderTextures or GraphicsTextures that have [the RenderTarget flag](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) enabled). Use [Graphics.Blit](Graphics.Blit.md) instead.

You can't use `ConvertTexture` if you use OpenGL with MacOS. Depending on your graphics API, you might not be able to do some types of conversions. For more information on compatibility, see [SystemInfo.copyTextureSupport](SystemInfo-copyTextureSupport.md), [CopyTextureSupport](Rendering.CopyTextureSupport.md) and [Graphics.CopyTexture](Graphics.CopyTexture.md).  
  
To copy the converted texture from the GPU to the CPU, use Texture2D.RequestIntoNativeArray.  
  
Additional resources: [CopyTextureSupport](Rendering.CopyTextureSupport.md).
