---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetIdentifier-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetIdentifier-ctor.html"
source_sha256: b64bf48dc0f4b80aaf77b7a35313b316590e4d57079726f6f770989c10ea0334
---

# RenderTargetIdentifier Constructor

## Declaration

```csharp
public RenderTargetIdentifier(Rendering.BuiltinRenderTextureType type);
```

## Declaration

```csharp
public RenderTargetIdentifier(string name);
```

## Declaration

```csharp
public RenderTargetIdentifier(int nameID);
```

## Declaration

```csharp
public RenderTargetIdentifier(Texture tex);
```

## Declaration

```csharp
public RenderTargetIdentifier(Rendering.RenderTargetIdentifier renderTargetIdentifier,
int mipLevel,
CubemapFace cubeFace,
int depthSlice);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Built-in temporary render texture type. |
| name | Temporary render texture name. |
| nameID | Temporary render texture name (as integer, see [Shader.PropertyToID](Shader.PropertyToID.md)). |
| tex | RenderTexture or Texture object to use. |
| mipLevel | MipLevel of the RenderTexture to use. |
| cubemapFace | Cubemap face of the Cubemap RenderTexture to use. |
| depthSlice | Depth slice of the Array RenderTexture to use. The symbolic constant [RenderTargetIdentifier.AllDepthSlices](Rendering.RenderTargetIdentifier.AllDepthSlices.md) indicates that all slices should be bound for rendering. The default value is 0. |
| renderTargetIdentifier | An existing render target identifier. |

### Description

Creates a render target identifier.

Textures can be identified in a number of ways, for example a [RenderTexture](RenderTexture.md) object, or a [Texture](Texture.md) object, or one of built-in render textures ([BuiltinRenderTextureType](Rendering.BuiltinRenderTextureType.md)), or a temporary render texture with a name (that was created using [CommandBuffer.GetTemporaryRT](Rendering.CommandBuffer.GetTemporaryRT.md)).  
  
RenderTargetIdentifier can be implicitly created from a RenderTexture reference, or a Texture reference, or a BuiltinRenderTextureType, or a name.  
  
A RenderTargetIdentifier created from Texture reference is only valid when passed to [CommandBuffer.SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md)  
  
See Also: [CommandBuffer.SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md), [CommandBuffer.SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md).
