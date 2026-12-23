---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElementFocusRing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElementFocusRing.html"
source_sha256: a24b1ceb23139b3660d1c164d9cf1fc6aed78985ed545bec68434d09a84905bf
---

# VisualElementFocusRing

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

  

Implements interfaces:[IFocusRing](UIElements.IFocusRing.md)

## Declaration

```csharp

```

### Description

Implementation of a linear focus ring. Elements are sorted according to their focusIndex.

### Properties

| Property | Description |
| --- | --- |
| [defaultFocusOrder](UIElements.VisualElementFocusRing-defaultFocusOrder.md) | The focus order for elements having 0 has a focusIndex. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VisualElementFocusRing](UIElements.VisualElementFocusRing-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetFocusChangeDirection](UIElements.VisualElementFocusRing.GetFocusChangeDirection.md) | Get the direction of the focus change for the given event. For example, when the Tab key is pressed, focus should be given to the element to the right in the focus ring. |
| [GetNextFocusable](UIElements.VisualElementFocusRing.GetNextFocusable.md) | Get the next element in the given direction. |
