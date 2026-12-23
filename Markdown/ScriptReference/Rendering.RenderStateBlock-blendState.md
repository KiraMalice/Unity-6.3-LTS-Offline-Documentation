---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-blendState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-blendState.html"
source_sha256: ff59baff30c301136de1d2fb10b8cd7f9c8750bccd9c569c6f341aaa28a7e7c9
---

# [RenderStateBlock](Rendering.RenderStateBlock.md).blendState

## Declaration

```csharp
public Rendering.BlendState blendState;
```

### Description

Specifies the new blend state.

Unity applies these values to the GPU's render state if [RenderStateBlock.mask](Rendering.RenderStateBlock-mask.md) includes a value of [RenderStateMask.Blend](Rendering.RenderStateMask.Blend.md).  
  
The default value is [BlendState.defaultValue](Rendering.BlendState-defaultValue.md).
