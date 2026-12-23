---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetFlags.html"
source_sha256: 797784ca2cfec93c51fc0f934a49e9fd6b927b392cae8cf4e68807e5e4b5ea69
---

# RenderTargetFlags

enumeration

## Declaration

```csharp

```

### Description

This enum describes optional flags for the [RenderTargetBinding](Rendering.RenderTargetBinding.md) structure.

This enum describes optional flags for the [RenderTargetBinding](Rendering.RenderTargetBinding.md) structure.

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.RenderTargetFlags.None.md) | No flag option (0). |
| [ReadOnlyDepth](Rendering.RenderTargetFlags.ReadOnlyDepth.md) | The depth buffer bound for rendering may also bound as a samplable texture to the graphics pipeline: some platforms require the depth buffer to be set to read-only mode in such cases (D3D11, Vulkan). This flag can be used for both packed depth-stencil as well as separate depth-stencil formats. |
| [ReadOnlyStencil](Rendering.RenderTargetFlags.ReadOnlyStencil.md) | The stencil buffer bound for rendering may also bound as a samplable texture to the graphics pipeline: some platforms require the stencil buffer to be set to read-only mode in such cases (D3D11, Vulkan). This flag can be used for both packed depth-stencil as well as separate depth-stencil formats. |
| [ReadOnlyDepthStencil](Rendering.RenderTargetFlags.ReadOnlyDepthStencil.md) | Both depth and stencil buffers bound for rendering may be bound as samplable textures to the graphics pipeline: some platforms require the depth and stencil buffers to be set to read-only mode in such cases (D3D11, Vulkan). This flag can be used for both packed depth-stencil as well as separate depth-stencil formats. This flag is a bitwise combination of RenderTargetFlags.ReadOnlyDepth and RenderTargetFlags.ReadOnlyStencil. |
