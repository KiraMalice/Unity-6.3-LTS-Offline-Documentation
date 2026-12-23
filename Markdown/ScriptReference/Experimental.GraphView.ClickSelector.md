---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ClickSelector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ClickSelector.html"
source_sha256: 7e1589d86b617877c7dbcd76b74f282b80db557ea9fc407204acc09fc6b256f6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ClickSelector

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

## Declaration

```csharp

```

### Description

Selects element on single click.

### Constructors

| Constructor | Description |
| --- | --- |
| [ClickSelector](Experimental.GraphView.ClickSelector-ctor.md) | Constructor for ClickSelector. |

### Protected Methods

| Method | Description |
| --- | --- |
| [OnMouseDown](Experimental.GraphView.ClickSelector.OnMouseDown.md) | Called on mouse down event. |
| [RegisterCallbacksOnTarget](Experimental.GraphView.ClickSelector.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.ClickSelector.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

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
