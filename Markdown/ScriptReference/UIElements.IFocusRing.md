---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IFocusRing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IFocusRing.html"
source_sha256: 86c20dc082dab41cdd30303c17a57d98acf90e0091931f7a06b7bb11afb6e454
---

# IFocusRing

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Interface for classes implementing focus rings.

When the [EventDispatcher](UIElements.EventDispatcher.md) processes navigation and pointer events, it
automatically uses this interface to generate corresponding Focus events if applicable.
  
  
Each Panel's [FocusController](UIElements.FocusController.md) has a focus ring implementation automatically assigned to it.
The type of that focus ring depends on the associated Panel's [ContextType](UIElements.ContextType.md).  
  
 For Editor-type Panels, only [NavigationMoveEvent](UIElements.NavigationMoveEvent.md) events in the following directions are
considered:

- [NavigationMoveEvent.Direction.Next](UIElements.NavigationMoveEvent.Direction.Next.md),
- [NavigationMoveEvent.Direction.Previous](UIElements.NavigationMoveEvent.Direction.Previous.md).

For Player-type Panels, the following directions are also considered:

- [NavigationMoveEvent.Direction.Left](UIElements.NavigationMoveEvent.Direction.Left.md),
- [NavigationMoveEvent.Direction.Right](UIElements.NavigationMoveEvent.Direction.Right.md),
- [NavigationMoveEvent.Direction.Up](UIElements.NavigationMoveEvent.Direction.Up.md),
- [NavigationMoveEvent.Direction.Down](UIElements.NavigationMoveEvent.Direction.Down.md).

See also
[How can I change what element is focused next](../Manual/UIE-faq-event-and-input-system.md#directional-nav.html) for
an example of a workaround solution if the assigned focus ring navigation rules don't correspond to your needs.
  
  
Additional resources: [FocusController](UIElements.FocusController.md)

### Public Methods

| Method | Description |
| --- | --- |
| [GetFocusChangeDirection](UIElements.IFocusRing.GetFocusChangeDirection.md) | Get the direction of the focus change for the given event. |
| [GetNextFocusable](UIElements.IFocusRing.GetNextFocusable.md) | Get the next element in the given direction. |
