---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-stencilState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-stencilState.html"
source_sha256: 9a46e192f3ca49a81b0d679fe20b43620875247ddd4d76cedefda23e94120d21
---

# [RenderStateBlock](Rendering.RenderStateBlock.md).stencilState

## Declaration

```csharp
public Rendering.StencilState stencilState;
```

### Description

Specifies the new stencil state.

Unity applies these values to the GPU's render state if [RenderStateBlock.mask](Rendering.RenderStateBlock-mask.md) includes a value of [RenderStateMask.Stencil](Rendering.RenderStateMask.Stencil.md).  
  
The default value is [StencilState.defaultValue](Rendering.StencilState-defaultValue.md).
