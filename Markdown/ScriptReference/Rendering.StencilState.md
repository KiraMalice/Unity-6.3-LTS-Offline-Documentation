---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.StencilState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.StencilState.html"
source_sha256: b09984f93fbd9bdf771be45f1eddb74eda827398cc4da3628c164b810bbd521a
---

# StencilState

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Values for the stencil state.

Use this with [RenderStateBlock](Rendering.RenderStateBlock.md) and ScriptableRenderContext.DrawRenderers to override the GPU's render state.  
  
Corresponds to the `Stencil` command in [ShaderLab](../Manual/SL-Reference.md).  
  
Additional resources: [RenderStateBlock](Rendering.RenderStateBlock.md), [[ScriptableRenderContext.DrawRenderers], [ShaderLab command: Stencil](../Manual/SL-Stencil.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultValue](Rendering.StencilState-defaultValue.md) | Default values for the stencil state. |

### Properties

| Property | Description |
| --- | --- |
| [compareFunctionBack](Rendering.StencilState-compareFunctionBack.md) | The function used to compare the reference value to the current contents of the buffer for back-facing geometry. |
| [compareFunctionFront](Rendering.StencilState-compareFunctionFront.md) | The function used to compare the reference value to the current contents of the buffer for front-facing geometry. |
| [enabled](Rendering.StencilState-enabled.md) | Controls whether the stencil buffer is enabled. |
| [failOperationBack](Rendering.StencilState-failOperationBack.md) | What to do with the contents of the buffer if the stencil test fails for back-facing geometry. |
| [failOperationFront](Rendering.StencilState-failOperationFront.md) | What to do with the contents of the buffer if the stencil test fails for front-facing geometry. |
| [passOperationBack](Rendering.StencilState-passOperationBack.md) | What to do with the contents of the buffer if the stencil test (and the depth test) passes for back-facing geometry. |
| [passOperationFront](Rendering.StencilState-passOperationFront.md) | What to do with the contents of the buffer if the stencil test (and the depth test) passes for front-facing geometry. |
| [readMask](Rendering.StencilState-readMask.md) | An 8 bit mask as an 0–255 integer, used when comparing the reference value with the contents of the buffer. |
| [writeMask](Rendering.StencilState-writeMask.md) | An 8 bit mask as an 0–255 integer, used when writing to the buffer. |
| [zFailOperationBack](Rendering.StencilState-zFailOperationBack.md) | What to do with the contents of the buffer if the stencil test passes, but the depth test fails for back-facing geometry. |
| [zFailOperationFront](Rendering.StencilState-zFailOperationFront.md) | What to do with the contents of the buffer if the stencil test passes, but the depth test fails for front-facing geometry. |

### Constructors

| Constructor | Description |
| --- | --- |
| [StencilState](Rendering.StencilState-ctor.md) | Creates a new stencil state with the given values. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetCompareFunction](Rendering.StencilState.SetCompareFunction.md) | The function used to compare the reference value to the current contents of the buffer. |
| [SetFailOperation](Rendering.StencilState.SetFailOperation.md) | What to do with the contents of the buffer if the stencil test fails. |
| [SetPassOperation](Rendering.StencilState.SetPassOperation.md) | What to do with the contents of the buffer if the stencil test (and the depth test) passes. |
| [SetZFailOperation](Rendering.StencilState.SetZFailOperation.md) | What to do with the contents of the buffer if the stencil test passes, but the depth test fails. |
