---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Graphics.SetRenderTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Graphics.SetRenderTarget.html"
source_sha256: 97334f6deddb0c3cf642ab6afd53463367b57e43f5d3bad5f7213ba738e3894e
---

# [Graphics](Graphics.md).SetRenderTarget

## Declaration

```csharp
public static void SetRenderTarget(RenderTexture rt,
int mipLevel = 0,
CubemapFace face = CubemapFace.Unknown,
int depthSlice = 0);
```

## Declaration

```csharp
public static void SetRenderTarget(Rendering.GraphicsTexture rt,
int mipLevel = 0,
CubemapFace face = CubemapFace.Unknown,
int depthSlice = 0);
```

## Declaration

```csharp
public static void SetRenderTarget(RenderBuffer[] colorBuffers,
RenderBuffer depthBuffer);
```

## Declaration

```csharp
public static void SetRenderTarget(RenderBuffer colorBuffer,
RenderBuffer depthBuffer,
int mipLevel = 0,
CubemapFace face = CubemapFace.Unknown,
int depthSlice = 0);
```

## Declaration

```csharp
public static void SetRenderTarget(RenderTargetSetup setup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rt | [RenderTexture](RenderTexture.md) or [GraphicsTexture](Rendering.GraphicsTexture.md) to set as active render target. |
| mipLevel | Mipmap level to render into (use 0 if not mipmapped). |
| face | Cubemap face to render into (use Unknown if not a cubemap). |
| depthSlice | Depth slice to render into (use 0 if not a 3D or 2DArray render target). |
| colorBuffer | Color buffer to render into. |
| depthBuffer | Depth buffer to render into. |
| colorBuffers | Color buffers to render into (for multiple render target effects). |
| setup | Full render target setup information. |

### Description

Sets current render target.

This function sets which [RenderTexture](RenderTexture.md), [GraphicsTexture](Rendering.GraphicsTexture.md), or a [RenderBuffer](RenderBuffer.md) combination will be
rendered into next. Use it when implementing custom rendering algorithms, where
you need to render something into a render target texture manually.  
  
Variants with mipLevel and face arguments enable rendering into a specific mipmap level
of a texture, or specific cubemap face of a cubemap RenderTexture/GraphicsTexture.
Variants with depthSlice allow rendering into a specific slice of a 3D or 2DArray render texture.  
  
The function call with colorBuffers array enables techniques that use
Multiple Render Targets (MRT), where fragment shader can output more
than one final color.  
  
Calling SetRenderTarget with just a RenderTexture or GraphicsTexture argument is the same as setting the [RenderTexture.active](RenderTexture-active.md) and [GraphicsTexture.active](Rendering.GraphicsTexture-active.md) property.
To set a GraphicsTexture as the render target, it must have GraphicsTextureDescFlags.RenderTarget enabled in GraphicsTexture.descriptor.flags.  
  
Note that in Linear color space, it is important to have the correct sRGB<->Linear color conversion
state set. Depending on what was rendered previously, the current state might not be the one you expect.
You should consider setting [GL.sRGBWrite](GL-sRGBWrite.md) as you need it before doing SetRenderTarget or any other
manual rendering.  
  
Additional resources: [RenderTexture](RenderTexture.md), [GraphicsTexture](Rendering.GraphicsTexture.md), [Graphics.activeColorBuffer](Graphics-activeColorBuffer.md), [Graphics.activeDepthBuffer](Graphics-activeDepthBuffer.md), [SystemInfo.supportedRenderTargetCount](SystemInfo-supportedRenderTargetCount.md).
