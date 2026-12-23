---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UsageHints.DynamicTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UsageHints.DynamicTransform.html"
source_sha256: b4e227336b5f3161be88ad693ed3f69d12694236d6ea7fa2dfa9f5b3b892415c
---

# [UsageHints](UIElements.UsageHints.md).DynamicTransform

## Declaration

```csharp

```

### Description

Optimizes rendering of a [VisualElement](UIElements.VisualElement.md) for frequent position and
transformation changes.

This option uses the GPU instead of CPU to perform the VisualElement's vertex transformation.  
  
Use this option on a VisualElement that changes any of the following style properties:

- `left`
- `top`
- `right`
- `bottom`
- `position`
- `transform-origin`
- `rotate`
- `scale`
- `translate`
