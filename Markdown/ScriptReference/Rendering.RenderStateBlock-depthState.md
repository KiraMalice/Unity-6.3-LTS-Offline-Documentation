---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock-depthState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock-depthState.html"
source_sha256: bc5c94541c1927d0ba120afb7f6e0ef2effd7bd14fb2410563e301628352a9a0
---

# [RenderStateBlock](Rendering.RenderStateBlock.md).depthState

## Declaration

```csharp
public Rendering.DepthState depthState;
```

### Description

Specifies the new depth state.

Unity applies these values to the GPU's render state if [RenderStateBlock.mask](Rendering.RenderStateBlock-mask.md) includes a value of [RenderStateMask.Depth](Rendering.RenderStateMask.Depth.md).  
  
The default value is [DepthState.defaultValue](Rendering.DepthState-defaultValue.md).
