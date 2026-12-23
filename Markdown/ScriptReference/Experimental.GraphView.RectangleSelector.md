---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.RectangleSelector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.RectangleSelector.html"
source_sha256: 7a59bb77f3caad8cb04224e729f644bf027c8b90f9213804dd1f1f8c979b5a9a
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# RectangleSelector

class in
UnityEditor.Experimental.GraphView

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

## Declaration

```csharp

```

### Description

Rectangle selection box manipulator.

### Constructors

| Constructor | Description |
| --- | --- |
| [RectangleSelector](Experimental.GraphView.RectangleSelector-ctor.md) | RectangleSelector's constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [ComputeAxisAlignedBound](Experimental.GraphView.RectangleSelector.ComputeAxisAlignedBound.md) | Computer the axis-aligned bound rectangle. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RegisterCallbacksOnTarget](Experimental.GraphView.RectangleSelector.RegisterCallbacksOnTarget.md) | Called to register click event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](Experimental.GraphView.RectangleSelector.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |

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
