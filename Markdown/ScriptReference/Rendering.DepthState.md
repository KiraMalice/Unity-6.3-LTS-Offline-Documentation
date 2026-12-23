---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DepthState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DepthState.html"
source_sha256: 237513fc419be2f8f00abf63aded2bcc370b9a3e7c45d0731d13f89a77799ef1
---

# DepthState

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Values for the depth state.

Use this with [RenderStateBlock](Rendering.RenderStateBlock.md) and ScriptableRenderContext.DrawRenderers to override the GPU's render state.  
  
Corresponds to the `ZTest` and `ZWrite` commands in [ShaderLab](../Manual/SL-Reference.md).  
  
Additional resources: [RenderStateBlock](Rendering.RenderStateBlock.md), [[ScriptableRenderContext.DrawRenderers], [ShaderLab command: ZTest](../Manual/SL-ZTest.md), [ShaderLab command: ZWrite](../Manual/SL-ZWrite.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultValue](Rendering.DepthState-defaultValue.md) | Default values for the depth state. |

### Properties

| Property | Description |
| --- | --- |
| [compareFunction](Rendering.DepthState-compareFunction.md) | How should depth testing be performed. |
| [writeEnabled](Rendering.DepthState-writeEnabled.md) | Controls whether pixels from this object are written to the depth buffer. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DepthState](Rendering.DepthState-ctor.md) | Creates a new depth state with the given values. |
