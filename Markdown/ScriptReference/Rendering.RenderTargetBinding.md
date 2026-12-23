---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding.html"
source_sha256: e1c70e7ba8bd3a8d599cd2d0c9117115092400c3890a7f238df14891209190ce
---

# RenderTargetBinding

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes a render target with one or more color buffers, a depth/stencil buffer and the associated load/store-actions that are applied when the render target is active.

This data structure is similiar to [RenderTargetSetup](RenderTargetSetup.md), but relies on a [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md) to ensure compatability with [CommandBuffer.SetRenderTarget](Rendering.CommandBuffer.SetRenderTarget.md).  
  
To render to a specific mipmap level, cubemap face or depth slice the [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md) should be created accordingly.  
  
Note: the number of load- and store-actions specified for color buffers must be equal to the number of color buffers.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md).

### Properties

| Property | Description |
| --- | --- |
| [colorLoadActions](Rendering.RenderTargetBinding-colorLoadActions.md) | Load actions for color buffers. |
| [colorRenderTargets](Rendering.RenderTargetBinding-colorRenderTargets.md) | Color buffers to use as render targets. |
| [colorStoreActions](Rendering.RenderTargetBinding-colorStoreActions.md) | Store actions for color buffers. |
| [depthLoadAction](Rendering.RenderTargetBinding-depthLoadAction.md) | Load action for the depth/stencil buffer. |
| [depthRenderTarget](Rendering.RenderTargetBinding-depthRenderTarget.md) | Depth/stencil buffer to use as render target. |
| [depthStoreAction](Rendering.RenderTargetBinding-depthStoreAction.md) | Store action for the depth/stencil buffer. |
| [flags](Rendering.RenderTargetBinding-flags.md) | Optional flags. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderTargetBinding](Rendering.RenderTargetBinding-ctor.md) | Constructs RenderTargetBinding. |
