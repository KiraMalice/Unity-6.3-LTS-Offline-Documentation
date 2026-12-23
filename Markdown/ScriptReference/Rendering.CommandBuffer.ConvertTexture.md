---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ConvertTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ConvertTexture.html"
source_sha256: a5c8201892d96288f8b598b56147b67dccb884a25c90b7093015bb5f3e46daa4
---

# [CommandBuffer](Rendering.CommandBuffer.md).ConvertTexture

## Declaration

```csharp
public void ConvertTexture(Rendering.RenderTargetIdentifier src,
Rendering.RenderTargetIdentifier dst);
```

## Declaration

```csharp
public void ConvertTexture(Rendering.RenderTargetIdentifier src,
int srcElement,
Rendering.RenderTargetIdentifier dst,
int dstElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The source texture. The texture must be a Texture2D or Cubemap. |
| dst | The destination texture. The texture must be a Texture2D, Texture2DArray, Cubemap, or CubemapArray. The texture must also be uncompressed and correspond to a supported [RenderTextureFormat](RenderTextureFormat.md). |
| srcElement | The element in the source texture to copy from. Use [CubemapFace](CubemapFace.md) if `src` is a Cubemap. Set the value to `0` if `src` is a 2D texture. |
| dstElement | The element in the source texture to copy to. For example, the [CubemapFace](CubemapFace.md) in a Cubemap or the slice in a texture array. Set the value to `0` if `dst` is a 2D texture. |

### Description

Adds a command to copy the pixel data from one texture, convert the data into a different format, and copy it into another texture.

This method adds a command to convert and copy pixel data from one texture to another on the GPU.  
  
When you use `ConvertTexture`, Unity does the following:

1. Creates a temporary [RenderTexture](RenderTexture.md) that matches the size and format of the `dst` texture.
2. Uses [Graphics.Blit](Graphics.Blit.md) to copy from the `src` texture to the temporary render texture, and converts to the format of `dst`.
3. Uses [Graphics.CopyTexture](Graphics.CopyTexture.md) to copy from the temporary render texture to the `dst` texture.

This means it might be faster to convert the texture before you load it into Unity. Or if you can create `dst` as a render texture, you can use [CommandBuffer.Blit](Rendering.CommandBuffer.Blit.md) instead.  
  
You can use textures with different sizes for `src` and `dst`.  
  
`ConvertTexture` doesn't support the following conversions:

- Cubemap to Texture2D.
- Conversions that use RenderTextures - use [CommandBuffer.Blit](Rendering.CommandBuffer.Blit.md) instead.

You can't use `ConvertTexture` if you use OpenGL with MacOS. Depending on your graphics API, you might not be able to do some types of conversions. For more information on compatibility, see [SystemInfo.copyTextureSupport](SystemInfo-copyTextureSupport.md), [CopyTextureSupport](Rendering.CopyTextureSupport.md) and [CommandBuffer.CopyTexture](Rendering.CommandBuffer.CopyTexture.md).  
  
To copy the converted texture from the GPU to the CPU, use Texture2D.RequestIntoNativeArray.  
  
Additional resources: [CopyTextureSupport](Rendering.CopyTextureSupport.md).
