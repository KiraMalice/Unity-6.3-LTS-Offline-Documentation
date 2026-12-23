---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.GetTemporaryRTArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.GetTemporaryRTArray.html"
source_sha256: 895448dcec62d78a6381036240f0191169c8e440e3197c38616e3507bc0cc582
---

# [CommandBuffer](Rendering.CommandBuffer.md).GetTemporaryRTArray

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
Experimental.Rendering.GraphicsFormat format,
int antiAliasing,
bool enableRandomWrite,
bool useDynamicScale);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
Experimental.Rendering.GraphicsFormat format,
int antiAliasing,
bool enableRandomWrite);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
Experimental.Rendering.GraphicsFormat format,
int antiAliasing);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
RenderTextureFormat format,
RenderTextureReadWrite readWrite,
int antiAliasing);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
RenderTextureFormat format,
RenderTextureReadWrite readWrite);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
RenderTextureFormat format);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices);
```

## Declaration

```csharp
public void GetTemporaryRTArray(int nameID,
int width,
int height,
int slices,
int depthBuffer,
FilterMode filter,
RenderTextureFormat format,
RenderTextureReadWrite readWrite,
int antiAliasing,
bool enableRandomWrite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Shader property name for this texture. |
| width | Width in pixels, or -1 for "camera pixel width". |
| height | Height in pixels, or -1 for "camera pixel height". |
| slices | Number of slices in texture array. |
| depthBuffer | Depth buffer bits (0, 16 or 24). |
| filter | Texture filtering mode (default is Point). |
| format | Format of the render texture (default is ARGB32). |
| readWrite | Color space conversion mode. |
| antiAliasing | Anti-aliasing (default is no anti-aliasing). |
| enableRandomWrite | Should random-write access into the texture be enabled (default is false). |
| useDynamicScale | Whether to enable [DynamicResolution](../Manual/DynamicResolution.md) for the texture array. |

### Description

Add a "get a temporary render texture array" command.

This creates a temporary render texture array with given parameters, and sets it up as a global shader property with nameID. Use [Shader.PropertyToID](Shader.PropertyToID.md) to create the integer name.  
  
Release the temporary render texture array using [ReleaseTemporaryRT](Rendering.CommandBuffer.ReleaseTemporaryRT.md), passing the same nameID. Any temporary textures that were not explicitly released will be removed after camera is done rendering, or after [Graphics.ExecuteCommandBuffer](Graphics.ExecuteCommandBuffer.md) is done.  
  
After getting a temporary render texture array, you can set it as active ([SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md)) or blit to/from it ([Blit](Rendering.CommandBuffer.Blit.md)). You do not explicitly need to preserve active render targets during command buffer execution (current render targets are saved & restored afterwards).  
  
Additional resources: [ReleaseTemporaryRT](Rendering.CommandBuffer.ReleaseTemporaryRT.md), [SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md), [Blit](Rendering.CommandBuffer.Blit.md).
