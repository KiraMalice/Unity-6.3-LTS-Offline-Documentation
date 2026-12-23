---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-stencilReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-stencilReference.html"
source_sha256: f0f97967562c80c2e8899bd2ab91fc1eea40cbe21f0e53e98bb26662d289bd84
---

# [RenderStateBlock](Rendering.RenderStateBlock.md).stencilReference

## Declaration

```csharp
public int stencilReference;
```

### Description

The value to be compared against and/or the value to be written to the buffer, based on the stencil state.

Unity applies these values to the GPU's render state if [RenderStateBlock.mask](Rendering.RenderStateBlock-mask.md) includes a value of [RenderStateMask.Stencil](Rendering.RenderStateMask.Stencil.md).  
  
The default value is 0.
