---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RendererUtils.RendererListDesc.ConvertToParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RendererUtils.RendererListDesc.ConvertToParameters.html"
source_sha256: ce495adc810f56dc023eae7f84179a9ebf2eb9e2edf2a44e5b82de530ee1bbef
---

# [RendererListDesc](Rendering.RendererUtils.RendererListDesc.md).ConvertToParameters

## Declaration

```csharp
public static Rendering.RendererListParams ConvertToParameters(ref Rendering.RendererUtils.RendererListDesc desc);
```

### Returns

**RendererListParams**
If the RendererListDesc is valid, this returns a [RendererListParams](Rendering.RendererListParams.md) struct. Otherwise, this returns [RendererListParams.Invalid](Rendering.RendererListParams.Invalid.md).

### Description

Convert a given RendererListDesc to a [RendererListParams](Rendering.RendererListParams.md) struct with equivalent parameters.

Additional resources: [RendererListParams](Rendering.RendererListParams.md), [ScriptableRenderContext.CreateRendererList](Rendering.ScriptableRenderContext.CreateRendererList.md)
