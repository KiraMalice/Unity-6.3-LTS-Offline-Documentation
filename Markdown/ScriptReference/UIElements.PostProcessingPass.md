---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PostProcessingPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PostProcessingPass.html"
source_sha256: d9bcdc338702a2a590711088830844b1518ff089df2265575881e1e73a6cdc01
---

# PostProcessingPass

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Represents a post-processing effect that can be applied to a visual element.
This is used as part of a [FilterFunctionDefinition](UIElements.FilterFunctionDefinition.md).

### Properties

| Property | Description |
| --- | --- |
| [applySettingsCallback](UIElements.PostProcessingPass-applySettingsCallback.md) | The optional callback to apply the pass settings to the material property block. |
| [computeRequiredReadMarginsCallback](UIElements.PostProcessingPass-computeRequiredReadMarginsCallback.md) | The optional callback to compute the required read margins for the effect. |
| [computeRequiredWriteMarginsCallback](UIElements.PostProcessingPass-computeRequiredWriteMarginsCallback.md) | The optional callback to compute the required write margins for the effect. |
| [material](UIElements.PostProcessingPass-material.md) | The material to use for the effect. |
| [parameterBindings](UIElements.PostProcessingPass-parameterBindings.md) | The parameter bindings for the effect. |
| [passIndex](UIElements.PostProcessingPass-passIndex.md) | The pass index to use in the material. |
| [writeMargins](UIElements.PostProcessingPass-writeMargins.md) | The extra margins, in points, required for the effect to write to destination texture. |

### Delegates

| Delegate | Description |
| --- | --- |
| [ApplyFilterPassSettingsDelegate](UIElements.PostProcessingPass.ApplyFilterPassSettingsDelegate.md) | The optional callback to prepare the material property block for the effect. |
| [ComputeRequiredMarginsDelegate](UIElements.PostProcessingPass.ComputeRequiredMarginsDelegate.md) | The optional callback to compute the required read and write margins for the effect. |
