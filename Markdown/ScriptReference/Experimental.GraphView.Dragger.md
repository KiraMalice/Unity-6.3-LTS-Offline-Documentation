---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Dragger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Dragger.html"
source_sha256: c0c13b485d3461a656c14432a019cb3683e14d0b68950a7e1d88000a5aa9c8cb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# Dragger

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

## Declaration

```csharp

```

### Description

Base manipulator for mouse-dragging elements.

### Properties

| Property | Description |
| --- | --- |
| [clampToParentEdges](Experimental.GraphView.Dragger-clampToParentEdges.md) | If true, it does not allow the dragged element to exit the parent's edges. |
| [panSpeed](Experimental.GraphView.Dragger-panSpeed.md) | When elements are dragged near the edges of the Graph, panning occurs. This controls the speed for said panning. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Dragger](Experimental.GraphView.Dragger-ctor.md) | Dragger constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CalculatePosition](Experimental.GraphView.Dragger.CalculatePosition.md) | Calculate new position of the dragged element. |
| [OnMouseDown](Experimental.GraphView.Dragger.OnMouseDown.md) | Called on mouse down event. |
| [OnMouseMove](Experimental.GraphView.Dragger.OnMouseMove.md) | Called on mouse move event. |
| [OnMouseUp](Experimental.GraphView.Dragger.OnMouseUp.md) | Called on mouse up event. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.Dragger.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.Dragger.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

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
