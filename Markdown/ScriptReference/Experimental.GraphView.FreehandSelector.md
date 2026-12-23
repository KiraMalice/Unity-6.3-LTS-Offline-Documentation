---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.FreehandSelector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.FreehandSelector.html"
source_sha256: cd82c14609c72540ec90ba8e158e9d540962ebea1b3d367a488403ec1035c46e
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# FreehandSelector

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

## Declaration

```csharp

```

### Description

Freehand selection tool.

### Constructors

| Constructor | Description |
| --- | --- |
| [FreehandSelector](Experimental.GraphView.FreehandSelector-ctor.md) | FreehandSelector constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RegisterCallbacksOnTarget](Experimental.GraphView.FreehandSelector.RegisterCallbacksOnTarget.md) | Register callbacks on target VisualElement. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.FreehandSelector.UnregisterCallbacksFromTarget.md) | Unregister callbacks on target VisualElement. |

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
