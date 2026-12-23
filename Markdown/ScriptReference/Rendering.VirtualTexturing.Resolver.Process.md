---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VirtualTexturing.Resolver.Process.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VirtualTexturing.Resolver.Process.html"
source_sha256: f716e1a16facd7e9410963ed4129835b05d36890e86495274f1d8d3c9e7157ee
---

Virtual Texturing is experimental and not ready for production use. The feature and documentation might be changed or removed in the future.

# [Resolver](Rendering.VirtualTexturing.Resolver.md).Process

## Declaration

```csharp
public void Process(Rendering.CommandBuffer cmd,
Rendering.RenderTargetIdentifier rt,
int x,
int width,
int y,
int height,
int mip,
int slice);
```

## Declaration

```csharp
public void Process(Rendering.CommandBuffer cmd,
Rendering.RenderTargetIdentifier rt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The commandbuffer used to schedule processing. |
| rt | Texture containing the feedback data. |
| x | X position of the subrect that is processed. |
| width | Width of the subrect that is processed. |
| y | Y position of the subrect that is processed. |
| height | Height of the subrect that is processed. |
| mip | Miplevel of the texture to process. |
| slice | Arrayslice of the texture to process. |

### Description

Process the passed in feedback texture.
