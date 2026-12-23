---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseManipulator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseManipulator.html"
source_sha256: a959bb04b70d239ff76a99882d097464b1440c5c4ae1be46bdea2a98a6fe09fc
---

# MouseManipulator

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.Manipulator](UIElements.Manipulator.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

MouseManipulators have a list of activation filters.

### Properties

| Property | Description |
| --- | --- |
| [activators](UIElements.MouseManipulator-activators.md) | List of Activationfilters. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CanStartManipulation](UIElements.MouseManipulator.CanStartManipulation.md) | Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.MouseManipulator.CanStopManipulation.md) | Checks whether the MouseEvent is related to this Manipulator. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [target](UIElements.Manipulator-target.md) | VisualElement being manipulated. |

### Protected Methods

| Method | Description |
| --- | --- |
| [RegisterCallbacksOnTarget](UIElements.Manipulator.RegisterCallbacksOnTarget.md) | Called to register event callbacks on the target element. |
| [UnregisterCallbacksFromTarget](UIElements.Manipulator.UnregisterCallbacksFromTarget.md) | Called to unregister event callbacks from the target element. |
