---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Focusable-canGrabFocus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Focusable-canGrabFocus.html"
source_sha256: 7be303aec53de495e0a985116f9ccfd5d77d39d12fd6c69023220251a0dc2a00
---

# [Focusable](UIElements.Focusable.md).canGrabFocus

## Declaration

```csharp
public bool canGrabFocus;
```

### Description

Whether the element can be focused.

Returns true if the element meets all the following conditions:

- It's [focusable](UIElements.Focusable-focusable.md).
- It's [enabled](UIElements.VisualElement-enabledInHierarchy.md).
- It's [visible](UIElements.VisualElement-visible.md).
- It's display style isn't [DisplayStyle.None](UIElements.DisplayStyle.None.md).
- It has a parent that [delegates focus](UIElements.Focusable-delegatesFocus.md), and the parent must also meet these conditions.

For more information, refer to [Focus system in UI Toolkit](../Manual/UIE-focus-order.md).
  
  
Additional resources: [IStyle.display](UIElements.IStyle-display.md), [Focusable.Focus](UIElements.Focusable.Focus.md)
