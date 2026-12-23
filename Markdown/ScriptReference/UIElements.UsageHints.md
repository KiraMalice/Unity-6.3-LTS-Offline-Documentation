---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.html"
source_sha256: 5ddf2ddd42cf22bf5c4f94412075fe0cdb2cb108933bd53d5d08403f8fe66a4a
---

# UsageHints

enumeration

## Declaration

```csharp

```

### Description

Offers a set of options that describe the intended usage patterns of a [VisualElement](UIElements.VisualElement.md).
These options serve as guidance for optimizations. You can set multiple
usage hints on an element. For example, if both position and color change, you can set both
DynamicTransform and DynamicColor.  
  
**Note**: Set the usage hints at edit time or before you add the [VisualElement](UIElements.VisualElement.md) to a panel.
In the case of transition, when it starts, the system might automatically add missing relevant
usage hints to avoid regenerating geometry in every frame. However, this causes a one-frame performance penalty
because the rendering data for the VisualElement and its descendants is regenerated.

### Properties

| Property | Description |
| --- | --- |
| [None](UIElements.UsageHints.None.md) | No particular hints applicable. |
| [DynamicTransform](UIElements.UsageHints.DynamicTransform.md) | Optimizes rendering of a VisualElement for frequent position and transformation changes. |
| [GroupTransform](UIElements.UsageHints.GroupTransform.md) | Optimizes rendering of a VisualElement that changes its transformation and position frequently, and has many descendants that have their hints set to DynamicTransform. |
| [MaskContainer](UIElements.UsageHints.MaskContainer.md) | Optimizes rendering of a VisualElement that has multiple descendants with nested masks. |
| [DynamicColor](UIElements.UsageHints.DynamicColor.md) | Optimizes rendering of a VisualElement for frequent color changes, such as a built-in style color being animated. |
| [DynamicPostProcessing](UIElements.UsageHints.DynamicPostProcessing.md) | Optimizes rendering of a VisualElement that is subject to have post-processing effects (filters) applied to it. |
| [LargePixelCoverage](UIElements.UsageHints.LargePixelCoverage.md) | Optimizes rendering of a VisuaElement that covers a large pixel area on screen. |
