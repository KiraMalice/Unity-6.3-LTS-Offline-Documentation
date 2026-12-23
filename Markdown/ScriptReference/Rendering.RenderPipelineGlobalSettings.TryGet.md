---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGlobalSettings.TryGet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGlobalSettings.TryGet.html"
source_sha256: ec1443d3d2f7c4f9b413f90dcaf77f1debfce42477dc8f797ab0cf2e5ff97821
---

# [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).TryGet

## Declaration

```csharp
protected bool TryGet(Type type,
out Rendering.IRenderPipelineGraphicsSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) interface to search for. |
| setting | A valid reference to the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) interface if it's found. |

### Returns

**bool**
True if the [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) instance is found.

### Description

Looks for a [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) interface in this instance of the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) asset and returns true if it's found.
