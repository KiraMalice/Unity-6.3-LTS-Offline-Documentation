---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.SelectionDragger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.SelectionDragger.html"
source_sha256: 0013fe5f9e557adb1a4cd162c198f55e6a70dcbb656e95046c29846e552e8374
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# SelectionDragger

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[Experimental.GraphView.Dragger](Experimental.GraphView.Dragger.md)

## Declaration

```csharp

```

### Description

Selection dragger manipulator.

### Constructors

| Constructor | Description |
| --- | --- |
| [SelectionDragger](Experimental.GraphView.SelectionDragger-ctor.md) | SelectionDragger's constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnMouseDown](Experimental.GraphView.SelectionDragger.OnMouseDown.md) | Called on mouse down event. |
| [OnMouseMove](Experimental.GraphView.SelectionDragger.OnMouseMove.md) | Called on mouse move event. |
| [OnMouseUp](Experimental.GraphView.SelectionDragger.OnMouseUp.md) | Called on mouse up event. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.SelectionDragger.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.SelectionDragger.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [clampToParentEdges](Experimental.GraphView.Dragger-clampToParentEdges.md) | If true, it does not allow the dragged element to exit the parent's edges. |
| [panSpeed](Experimental.GraphView.Dragger-panSpeed.md) | When elements are dragged near the edges of the Graph, panning occurs. This controls the speed for said panning. |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
| [activators](UIElements.MouseManipulator-activators.md) | List of Activationfilters. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CalculatePosition](Experimental.GraphView.Dragger.CalculatePosition.md) | Calculate new position of the dragged element. |
| [CanStartManipulation](UIElements.MouseManipulator.CanStartManipulation.md) | Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.MouseManipulator.CanStopManipulation.md) | Checks whether the MouseEvent is related to this Manipulator. |
