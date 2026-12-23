---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerManipulator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerManipulator.html"
source_sha256: d9e4f98334988f2ec1a2f2321b4f2d775d737256b775215603c3402f10a4ed40
---

# PointerManipulator

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.MouseManipulator](UIElements.MouseManipulator.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

PointerManipulators have a list of activation filters.

### Protected Methods

| Method | Description |
| --- | --- |
| [CanStartManipulation](UIElements.PointerManipulator.CanStartManipulation.md) | Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.PointerManipulator.CanStopManipulation.md) | Checks whether the PointerEvent is related to this Manipulator. |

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
