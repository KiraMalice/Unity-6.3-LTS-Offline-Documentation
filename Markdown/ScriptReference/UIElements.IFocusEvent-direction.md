---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IFocusEvent-direction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IFocusEvent-direction.html"
source_sha256: 470ea57255277a64c497ade2a3eb73b418e5d2608ecf96090df94dd15e198cfd
---

# [IFocusEvent](UIElements.IFocusEvent.md).direction

## Declaration

```csharp
public UIElements.FocusChangeDirection direction;
```

### Description

Direction of the focus change.
This corresponds to the FocusChangeDirection used by the focus ring.

The [IFocusRing](UIElements.IFocusRing.md) implementation determines what focus events are generated
as a consequence of other input events.
Focus events generally occur after any of the following situations:

- A [NavigationMoveEvent](UIElements.NavigationMoveEvent.md)
- A [PointerDownEvent](UIElements.PointerDownEvent.md)
- Calling an element's [Focusable.Focus](UIElements.Focusable.Focus.md) or [Focusable.Blur](UIElements.Focusable.Blur.md) methods

The direction of the focus change contains information about the cause of the Focus event.
It can be null if the focus change didn't happen as a consequence of another event.
  
  
Additional resources: [VisualElementFocusChangeDirection](UIElements.VisualElementFocusChangeDirection.md), [IFocusRing](UIElements.IFocusRing.md)
