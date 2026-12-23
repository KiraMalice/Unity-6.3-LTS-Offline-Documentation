---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBinding-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBinding-ctor.html"
source_sha256: 97afec038781bf4c29980cbb280077bc2c6fef1b00616208aba0e8ad99dd221e
---

# RenderTargetBinding Constructor

## Declaration

```csharp
public RenderTargetBinding(Rendering.RenderTargetIdentifier colorRenderTarget,
Rendering.RenderBufferLoadAction colorLoadAction,
Rendering.RenderBufferStoreAction colorStoreAction,
Rendering.RenderTargetIdentifier depthRenderTarget,
Rendering.RenderBufferLoadAction depthLoadAction,
Rendering.RenderBufferStoreAction depthStoreAction);
```

## Declaration

```csharp
public RenderTargetBinding(RenderTargetIdentifier[] colorRenderTargets,
RenderBufferLoadAction[] colorLoadActions,
RenderBufferStoreAction[] colorStoreActions,
Rendering.RenderTargetIdentifier depthRenderTarget,
Rendering.RenderBufferLoadAction depthLoadAction,
Rendering.RenderBufferStoreAction depthStoreAction);
```

## Declaration

```csharp
public RenderTargetBinding(RenderTargetSetup setup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| color | Color buffers to use as render targets. |
| depth | Depth buffer to use as render target. |
| colorLoadAction | Load actions for color buffers. |
| colorStoreAction | Store actions for color buffers. |
| depthLoadAction | Load action for the depth/stencil buffer. |
| depthStoreAction | Store action for the depth/stencil buffer. |

### Description

Constructs RenderTargetBinding.
