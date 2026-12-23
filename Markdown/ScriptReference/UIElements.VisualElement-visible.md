---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-visible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-visible.html"
source_sha256: be7c5cbb8a4889225592170a835f8c5dff0c165c2a51321a97e19ef138b62fc7
---

# [VisualElement](UIElements.VisualElement.md).visible

## Declaration

```csharp
public bool visible;
```

### Description

Indicates whether or not this element should be rendered.

The value of this property reflects the value of [IResolvedStyle.visibility](UIElements.IResolvedStyle-visibility.md) for this element.
The value is true for [Visibility.Visible](UIElements.Visibility.Visible.md) and false for [Visibility.Hidden](UIElements.Visibility.Hidden.md).
Writing to this property writes to [IStyle.visibility](UIElements.IStyle-visibility.md).  
  
 Invisible elements are ignored by pointer events and by [IPanel.Pick](UIElements.IPanel.Pick.md).
  
  
Additional resources: [VisualElement.resolvedStyle](UIElements.VisualElement-resolvedStyle.md), [VisualElement.style](UIElements.VisualElement-style.md)
