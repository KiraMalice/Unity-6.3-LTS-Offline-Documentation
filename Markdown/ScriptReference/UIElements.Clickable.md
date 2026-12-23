---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Clickable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Clickable.html"
source_sha256: 2cb50c169324e18863fb4c2e53a78f1b85ce09dfd733a0bc2481e3a6716b245a
---

# Clickable

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.PointerManipulator](UIElements.PointerManipulator.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Manipulator that tracks pointer events on an element and callbacks when the elements is clicked.

See [Clickable.clicked](UIElements.Clickable-clicked.md) for more information on what it means for an element to be clicked
in the context of this manipulator.

### Properties

| Property | Description |
| --- | --- |
| [active](UIElements.Clickable-active.md) | This property tracks the activation of the manipulator. Set it to true when the manipulator is activated. |
| [lastMousePosition](UIElements.Clickable-lastMousePosition.md) | Specifies the mouse position saved during the last mouse event on the target Element. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Clickable](UIElements.Clickable-ctor.md) | Constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Invoke](UIElements.Clickable.Invoke.md) | Invokes a click action. |
| [OnPointerDown](UIElements.Clickable.OnPointerDown.md) | This method is called when a PointerDownEvent is sent to the target element. |
| [OnPointerMove](UIElements.Clickable.OnPointerMove.md) | This method is called when a PointerMoveEvent is sent to the target element. |
| [OnPointerUp](UIElements.Clickable.OnPointerUp.md) | This method is called when a PointerUpEvent is sent to the target element. |
| [ProcessCancelEvent](UIElements.Clickable.ProcessCancelEvent.md) | This method processes the up cancel sent to the target Element. |
| [ProcessDownEvent](UIElements.Clickable.ProcessDownEvent.md) | This method processes the down event sent to the target Element. |
| [ProcessMoveEvent](UIElements.Clickable.ProcessMoveEvent.md) | This method processes the move event sent to the target Element. |
| [ProcessUpEvent](UIElements.Clickable.ProcessUpEvent.md) | This method processes the up event sent to the target Element. |
| [RegisterCallbacksOnTarget](UIElements.Clickable.RegisterCallbacksOnTarget.md) | Called to register mouse event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](UIElements.Clickable.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

### Events

| Event | Description |
| --- | --- |
| [clicked](UIElements.Clickable-clicked.md) | Callback triggered when the target element is clicked. |
| [clickedWithEventInfo](UIElements.Clickable-clickedWithEventInfo.md) | Callback triggered when the target element is clicked, including event data. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
| [activators](UIElements.MouseManipulator-activators.md) | List of Activationfilters. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CanStartManipulation](UIElements.MouseManipulator.CanStartManipulation.md) | Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.MouseManipulator.CanStopManipulation.md) | Checks whether the MouseEvent is related to this Manipulator. |
| [CanStartManipulation](UIElements.PointerManipulator.CanStartManipulation.md) | Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.PointerManipulator.CanStopManipulation.md) | Checks whether the PointerEvent is related to this Manipulator. |
