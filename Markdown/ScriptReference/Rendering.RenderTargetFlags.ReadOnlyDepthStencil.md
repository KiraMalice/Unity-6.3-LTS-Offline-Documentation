---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetFlags.ReadOnlyDepthStencil.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetFlags.ReadOnlyDepthStencil.html"
source_sha256: 47831f7394b1a7d15ef5e3518788bd79f56b0aec455d116d38756ef4f474a65e
---

# [RenderTargetFlags](Rendering.RenderTargetFlags.md).ReadOnlyDepthStencil

## Declaration

```csharp

```

### Description

Both depth and stencil buffers bound for rendering may be bound as samplable textures to the graphics pipeline: some platforms require the depth and stencil buffers to be set to read-only mode in such cases (D3D11, Vulkan). This flag can be used for both packed depth-stencil as well as separate depth-stencil formats.
This flag is a bitwise combination of [RenderTargetFlags.ReadOnlyDepth](Rendering.RenderTargetFlags.ReadOnlyDepth.md) and [RenderTargetFlags.ReadOnlyStencil](Rendering.RenderTargetFlags.ReadOnlyStencil.md).
