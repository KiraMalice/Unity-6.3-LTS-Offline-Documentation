---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderTargetBlendState-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderTargetBlendState-ctor.html"
source_sha256: a96211570839752a83c797155ea664775d37e4aad49798a88d4c4982b35782f0
---

# RenderTargetBlendState Constructor

## Declaration

```csharp
public RenderTargetBlendState(Rendering.ColorWriteMask writeMask,
Rendering.BlendMode sourceColorBlendMode,
Rendering.BlendMode destinationColorBlendMode,
Rendering.BlendMode sourceAlphaBlendMode,
Rendering.BlendMode destinationAlphaBlendMode,
Rendering.BlendOp colorBlendOperation,
Rendering.BlendOp alphaBlendOperation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| writeMask | Specifies which color components will get written into the target framebuffer. |
| sourceColorBlendMode | Blend factor used for the color (RGB) channel of the source. |
| destinationColorBlendMode | Blend factor used for the color (RGB) channel of the destination. |
| sourceAlphaBlendMode | Blend factor used for the alpha (A) channel of the source. |
| destinationAlphaBlendMode | Blend factor used for the alpha (A) channel of the destination. |
| colorBlendOperation | Operation used for blending the color (RGB) channel. |
| alphaBlendOperation | Operation used for blending the alpha (A) channel. |

### Description

Creates a new blend state with the given values.
