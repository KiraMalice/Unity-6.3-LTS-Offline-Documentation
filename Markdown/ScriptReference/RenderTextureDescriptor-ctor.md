---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-ctor.html"
source_sha256: ec74334f626ca98aebab34d216d3a5aa0a610bab699944a1b936029a46f4dccf
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).RenderTextureDescriptor Constructor

## Declaration

```csharp
public RenderTextureDescriptor(int width,
int height,
RenderTextureFormat colorFormat = RenderTextureFormat.Default,
int depthBufferBits = 0,
int mipCount = Texture.GenerateAllMips,
RenderTextureReadWrite readWrite = RenderTextureReadWrite.Linear);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width of the RenderTexture in pixels. |
| height | Height of the RenderTexture in pixels. |
| colorFormat | The color format for the RenderTexture. |
| depthStencilFormat | The depth stencil format for the RenderTexture. |
| depthBufferBits | The number of bits to use for the depth buffer. |
| mipCount | Amount of mips to allocate for the RenderTexture. |
| readWrite | How color space conversions are applied on texture read/write. |

### Description

Create a RenderTextureDescriptor with default values, or a certain width, height, and format.
