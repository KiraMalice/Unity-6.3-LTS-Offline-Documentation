---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderStateBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderStateBlock.html"
source_sha256: 5b9259f17c1164746e821ecbdf819629762be98faa75c39e49441f3c9a3a16dd
---

# RenderStateBlock

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A set of values that Unity uses to override the GPU's render state.

When you call ScriptableRenderContext.DrawRenderers, you can use this to override the render state for some or all of the geometry.  
  
**Note:** You must set [mask](Rendering.RenderStateBlock-mask.md) to tell Unity which parts of the render state to override to apply. For example, to apply the values in [blendState](Rendering.RenderStateBlock-blendState.md), [mask](Rendering.RenderStateBlock-mask.md) must include [RenderStateMask.Blend](Rendering.RenderStateMask.Blend.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class OverrideRenderStateExample
{
    ScriptableRenderContext scriptableRenderContext;

    // Placeholder data
    DrawingSettings exampleDrawingSettings;
    CullingResults exampleCullingResults = new CullingResults();
    FilteringSettings exampleFilteringSettings = new FilteringSettings();

    public void OverrideRenderState()
    {
        // Tell Unity how to override the render state when it draws the geometry.
        var stateBlock = new RenderStateBlock(RenderStateMask.Depth);
        stateBlock.depthState = new DepthState(true, CompareFunction.LessEqual);

        // Schedule the drawing operation.
        scriptableRenderContext.DrawRenderers(exampleCullingResults, ref exampleDrawingSettings, ref exampleFilteringSettings, ref stateBlock);

        // Perform all scheduled tasks, in the order that they were scheduled.
        scriptableRenderContext.Submit();
    }
}
```

Additional resources: ScriptableRenderContext.DrawRenderers, [RenderStateMask](Rendering.RenderStateMask.md).

### Properties

| Property | Description |
| --- | --- |
| [blendState](Rendering.RenderStateBlock-blendState.md) | Specifies the new blend state. |
| [depthState](Rendering.RenderStateBlock-depthState.md) | Specifies the new depth state. |
| [mask](Rendering.RenderStateBlock-mask.md) | Specifies which parts of the GPU's render state to override. |
| [rasterState](Rendering.RenderStateBlock-rasterState.md) | Specifies the new raster state. |
| [stencilReference](Rendering.RenderStateBlock-stencilReference.md) | The value to be compared against and/or the value to be written to the buffer, based on the stencil state. |
| [stencilState](Rendering.RenderStateBlock-stencilState.md) | Specifies the new stencil state. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RenderStateBlock](Rendering.RenderStateBlock-ctor.md) | Creates a new render state block with the specified mask. |
