---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IFocusRing.GetNextFocusable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IFocusRing.GetNextFocusable.html"
source_sha256: 226c588aa89bf1a79f5c869abd4cf9ce369f8dd9b8254a54ffbc9329bbc63645
---

# [IFocusRing](UIElements.IFocusRing.md).GetNextFocusable

## Declaration

```csharp
public UIElements.Focusable GetNextFocusable(UIElements.Focusable currentFocusable,
UIElements.FocusChangeDirection direction);
```

### Description

Get the next element in the given direction.

For example, in a [VisualElementFocusRing](UIElements.VisualElementFocusRing.md), the next element in the
[VisualElementFocusChangeDirection.right](UIElements.VisualElementFocusChangeDirection-right.md) by default is the element to the right of the current
element.
More precisely, the next element is the focusable element whose [Focusable.tabIndex](UIElements.Focusable-tabIndex.md) is the
closest to the current element in increasing order.
If no such element is found, the process wraps around and continues looking for a focusable element
starting at tabIndex=0 and proceeding in increasing order.  
  
 When the [EventDispatcher](UIElements.EventDispatcher.md) processes navigation and pointer events, it automatically calls
this method to generate Focus events.  
  
 The Focus event's [EventBase.target](UIElements.EventBase-target.md) matches the value returned by this method to generate it.
