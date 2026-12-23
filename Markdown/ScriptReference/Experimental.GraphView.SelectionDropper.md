---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.SelectionDropper.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.SelectionDropper.html"
source_sha256: d509d6e0b5b456d307da65fac8fce4c618a0e3419bbfa2390b814aa54840997f
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# SelectionDropper

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.Manipulator](UIElements.Manipulator.md)

## Declaration

```csharp

```

### Description

Selection drag&drop manipulator.

### Properties

| Property | Description |
| --- | --- |
| [activateButton](Experimental.GraphView.SelectionDropper-activateButton.md) | Mouse button used to activate the manipulator. |
| [clampToParentEdges](Experimental.GraphView.SelectionDropper-clampToParentEdges.md) | Clamp element being dragged to the parent's (usually the graph) edges. |
| [panSpeed](Experimental.GraphView.SelectionDropper-panSpeed.md) | When elements are dragged near the edges of the Graph, panning occurs. This controls the speed for said panning. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SelectionDropper](Experimental.GraphView.SelectionDropper-ctor.md) | SelectionDropper's constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnMouseDown](Experimental.GraphView.SelectionDropper.OnMouseDown.md) | Called on mouse down event. |
| [OnMouseMove](Experimental.GraphView.SelectionDropper.OnMouseMove.md) | Called on mouse move event. |
| [OnMouseUp](Experimental.GraphView.SelectionDropper.OnMouseUp.md) | Called on mouse up event. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.SelectionDropper.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.SelectionDropper.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
