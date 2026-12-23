---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.EdgeConnector_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.EdgeConnector_1.html"
source_sha256: 3139aa244594c2c3da23075a18fecac1f83f695259cc50696d8fee3d6130fdaa
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# EdgeConnector<T0>

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[Experimental.GraphView.EdgeConnector](Experimental.GraphView.EdgeConnector.md)

## Declaration

```csharp

```

### Description

Manipulator for creating new edges.

### Properties

| Property | Description |
| --- | --- |
| [edgeDragHelper](Experimental.GraphView.EdgeConnector_1-edgeDragHelper.md) | Reference to the edge drag helper. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EdgeConnector\_1](Experimental.GraphView.EdgeConnector_1-ctor.md) | EdgeConnector's constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [Abort](Experimental.GraphView.EdgeConnector_1.Abort.md) | Called when an edge creation is cancelled. |
| [OnMouseDown](Experimental.GraphView.EdgeConnector_1.OnMouseDown.md) | Called on mouse down event. |
| [OnMouseMove](Experimental.GraphView.EdgeConnector_1.OnMouseMove.md) | Called on mouse move event. |
| [OnMouseUp](Experimental.GraphView.EdgeConnector_1.OnMouseUp.md) | Called on mouse up event. |
| [OnPointerDown](Experimental.GraphView.EdgeConnector_1.OnPointerDown.md) | Called when a pointer down event occurs on the target element. |
| [OnPointerMove](Experimental.GraphView.EdgeConnector_1.OnPointerMove.md) | Called when a pointer move event occurs on the target element. |
| [OnPointerUp](Experimental.GraphView.EdgeConnector_1.OnPointerUp.md) | Called when a pointer up event occurs on the target element. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.EdgeConnector_1.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.EdgeConnector_1.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [edgeDragHelper](Experimental.GraphView.EdgeConnector-edgeDragHelper.md) | Reference to the edge drag helper. |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
| [activators](UIElements.MouseManipulator-activators.md) | List of Activationfilters. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CanStartManipulation](UIElements.MouseManipulator.CanStartManipulation.md) | Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.MouseManipulator.CanStopManipulation.md) | Checks whether the MouseEvent is related to this Manipulator. |
| [CanStartManipulation](UIElements.PointerManipulator.CanStartManipulation.md) | Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.PointerManipulator.CanStopManipulation.md) | Checks whether the PointerEvent is related to this Manipulator. |
