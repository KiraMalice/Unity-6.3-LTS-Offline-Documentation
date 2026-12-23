---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ContentDragger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ContentDragger.html"
source_sha256: 93f245fb0d4d96b19485992d8d6f0e77abc65c57f19ac3fd5ef37366ad30c625
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ContentDragger

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

## Declaration

```csharp

```

### Description

Manipulator that allows mouse-dragging of one or more elements.

### Properties

| Property | Description |
| --- | --- |
| [clampToParentEdges](Experimental.GraphView.ContentDragger-clampToParentEdges.md) | If true, it does not allow the dragged element to exit the parent's edges. |
| [panSpeed](Experimental.GraphView.ContentDragger-panSpeed.md) | When elements are dragged near the edges of the Graph, panning occurs. This controls the speed for said panning. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ContentDragger](Experimental.GraphView.ContentDragger-ctor.md) | ContentDragger constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CalculatePosition](Experimental.GraphView.ContentDragger.CalculatePosition.md) | Calculate new position of the dragged element. |
| [OnMouseDown](Experimental.GraphView.ContentDragger.OnMouseDown.md) | Called on mouse down event. |
| [OnMouseMove](Experimental.GraphView.ContentDragger.OnMouseMove.md) | Called on mouse move event. |
| [OnMouseUp](Experimental.GraphView.ContentDragger.OnMouseUp.md) | Called on mouse up event. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.ContentDragger.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.ContentDragger.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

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
