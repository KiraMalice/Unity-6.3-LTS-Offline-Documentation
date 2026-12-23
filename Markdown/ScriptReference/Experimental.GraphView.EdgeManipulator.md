---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.EdgeManipulator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.EdgeManipulator.html"
source_sha256: 03d32aca3ee6af0830655d6162a2a375961c2b7cc798b986ea990a8e473b399b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# EdgeManipulator

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.PointerManipulator](UIElements.PointerManipulator.md)

## Declaration

```csharp

```

### Description

Edge manipulator used to drag edges off ports and reconnect them elsewhere.

### Constructors

| Constructor | Description |
| --- | --- |
| [EdgeManipulator](Experimental.GraphView.EdgeManipulator-ctor.md) | EdgeManipulator's constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnKeyDown](Experimental.GraphView.EdgeManipulator.OnKeyDown.md) | Handle key down event. |
| [OnMouseDown](Experimental.GraphView.EdgeManipulator.OnMouseDown.md) | Handle mouse down event. |
| [OnMouseMove](Experimental.GraphView.EdgeManipulator.OnMouseMove.md) | Handle mouse move event. |
| [OnMouseUp](Experimental.GraphView.EdgeManipulator.OnMouseUp.md) | Handle mouse up event. |
| [OnPointerDown](Experimental.GraphView.EdgeManipulator.OnPointerDown.md) | Called when a pointer down event occurs. |
| [OnPointerMove](Experimental.GraphView.EdgeManipulator.OnPointerMove.md) | Called when a pointer move event occurs. |
| [OnPointerUp](Experimental.GraphView.EdgeManipulator.OnPointerUp.md) | Called when a pointer up event occurs. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.EdgeManipulator.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.EdgeManipulator.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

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
