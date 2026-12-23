---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IFocusRing.GetFocusChangeDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IFocusRing.GetFocusChangeDirection.html"
source_sha256: 96da6c7bdf843dbf6474301680be3dc269fd123f3d1ebd34d8648933645b765a
---

# [IFocusRing](UIElements.IFocusRing.md).GetFocusChangeDirection

## Declaration

```csharp
public UIElements.FocusChangeDirection GetFocusChangeDirection(UIElements.Focusable currentFocusable,
UIElements.EventBase e);
```

### Description

Get the direction of the focus change for the given event.

For example, in a [VisualElementFocusRing](UIElements.VisualElementFocusRing.md), when the Tab key is pressed, the focus change
direction should be [VisualElementFocusChangeDirection.right](UIElements.VisualElementFocusChangeDirection-right.md).  
  
 When the [EventDispatcher](UIElements.EventDispatcher.md) processes navigation and pointer events, it automatically calls
this method to generate Focus events.  
  
 The Focus event's [IFocusEvent.direction](UIElements.IFocusEvent-direction.md) matches the value returned by this method to
generate it.
