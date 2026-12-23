---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.EdgeConnector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.EdgeConnector.html"
source_sha256: 23feba45366a75bc250be5af2339a299eaf4435395ca02c496ade1f8324cb4ea
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# EdgeConnector

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.PointerManipulator](UIElements.PointerManipulator.md)

## Declaration

```csharp

```

### Description

Manipulator for creating new edges.

### Properties

| Property | Description |
| --- | --- |
| [edgeDragHelper](Experimental.GraphView.EdgeConnector-edgeDragHelper.md) | Reference to the edge drag helper. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |
| [activators](UIElements.MouseManipulator-activators.md) | List of Activationfilters. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RegisterCallbacksOnTarget](UIElements.Manipulator.RegisterCallbacksOnTarget.md) | Called to register event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](UIElements.Manipulator.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |
| [CanStartManipulation](UIElements.MouseManipulator.CanStartManipulation.md) | Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.MouseManipulator.CanStopManipulation.md) | Checks whether the MouseEvent is related to this Manipulator. |
| [CanStartManipulation](UIElements.PointerManipulator.CanStartManipulation.md) | Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.PointerManipulator.CanStopManipulation.md) | Checks whether the PointerEvent is related to this Manipulator. |
