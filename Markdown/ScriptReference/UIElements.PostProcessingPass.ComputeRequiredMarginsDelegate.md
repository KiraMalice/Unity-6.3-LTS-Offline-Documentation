---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PostProcessingPass.ComputeRequiredMarginsDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PostProcessingPass.ComputeRequiredMarginsDelegate.html"
source_sha256: c5a4df96ab1041d92ab028bb9b6d956423f28dbb70076bf77293345d28f4a1f9
---

# [PostProcessingPass](UIElements.PostProcessingPass.md).ComputeRequiredMarginsDelegate

## Declaration

```csharp
public delegate UIElements.PostProcessingMargins ComputeRequiredMarginsDelegate(UIElements.FilterFunction func);
```

### Parameters

| Parameter | Description |
| --- | --- |
| func | The filter function value. |

### Returns

**PostProcessingMargins**
The required margins for that effect for that [FilterFunction](UIElements.FilterFunction.md).

### Description

The optional callback to compute the required read and write margins for the effect.
