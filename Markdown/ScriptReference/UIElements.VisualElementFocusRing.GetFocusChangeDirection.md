---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementFocusRing.GetFocusChangeDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementFocusRing.GetFocusChangeDirection.html"
source_sha256: 8645371414a075024df2e5898dc129c8ad4e32724444a18f1f8cd3b9ef785cfa
---

# [VisualElementFocusRing](UIElements.VisualElementFocusRing.md).GetFocusChangeDirection

## Declaration

```csharp
public UIElements.FocusChangeDirection GetFocusChangeDirection(UIElements.Focusable currentFocusable,
UIElements.EventBase e);
```

### Description

Get the direction of the focus change for the given event. For example, when the Tab key is pressed, focus should be given to the element to the right in the focus ring.
