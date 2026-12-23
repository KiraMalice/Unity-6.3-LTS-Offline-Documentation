---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement-pickingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement-pickingMode.html"
source_sha256: 25605035e67b196fe7c426b88c78dc28980f0f060602e357965b89092094255e
---

# [VisualElement](UIElements.VisualElement.md).pickingMode

## Declaration

```csharp
public UIElements.PickingMode pickingMode;
```

### Description

Determines if this element can be the target of pointer events or
picked by [IPanel.Pick](UIElements.IPanel.Pick.md) queries.

Elements can not be picked if:

- They are invisible
- Their `style.display` is set to `DisplayStyle.None`

Elements with a picking mode of [PickingMode.Ignore](UIElements.PickingMode.Ignore.md) never receive the hover pseudo-state.
  
  
Additional resources: [VisualElement.visible](UIElements.VisualElement-visible.md), [IStyle.display](UIElements.IStyle-display.md)
