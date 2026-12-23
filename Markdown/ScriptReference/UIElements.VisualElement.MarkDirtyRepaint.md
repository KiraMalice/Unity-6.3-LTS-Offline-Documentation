---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.MarkDirtyRepaint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.MarkDirtyRepaint.html"
source_sha256: 9f0025ae75f7e812a5a8eb3a8b9a36ab4792e19b68a9f04d854bbf02dd6fdfb0
---

# [VisualElement](UIElements.VisualElement.md).MarkDirtyRepaint

## Declaration

```csharp
public void MarkDirtyRepaint();
```

### Description

Marks that the [VisualElement](UIElements.VisualElement.md) requires a repaint.

Don't call this method when you change the styles or properties of built-in controls, as this is automatically called when necessary.
However, you might need to call this method when your element has a custom [generateVisualContent](UIElements.VisualElement-generateVisualContent.md) that needs to be triggered, such as after you change a custom style or property.
