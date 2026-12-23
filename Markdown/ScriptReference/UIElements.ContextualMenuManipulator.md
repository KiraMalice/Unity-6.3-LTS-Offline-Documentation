---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ContextualMenuManipulator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ContextualMenuManipulator.html"
source_sha256: efc2f77e66c4da53f9e87ff16a5d9307fff30ae4075448dc9a3affc188d8d664
---

# ContextualMenuManipulator

class in
UnityEngine.UIElements

/

Inherits from:[UIElements.PointerManipulator](UIElements.PointerManipulator.md)

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Manipulator that displays a contextual menu when the user clicks the right mouse button or presses the menu key on the keyboard.

### Constructors

| Constructor | Description |
| --- | --- |
| [ContextualMenuManipulator](UIElements.ContextualMenuManipulator-ctor.md) | Constructor. |

### Protected Methods

| Method | Description |
| --- | --- |
| [IsOSXContextualMenuPlatform](UIElements.ContextualMenuManipulator.IsOSXContextualMenuPlatform.md) | Check whether the handling of contextual menu events needs to be adapted for OSX. |
| [RegisterCallbacksOnTarget](UIElements.ContextualMenuManipulator.RegisterCallbacksOnTarget.md) | Register the event callbacks on the manipulator target. |
| [UnregisterCallbacksFromTarget](UIElements.ContextualMenuManipulator.UnregisterCallbacksFromTarget.md) | Unregister the event callbacks from the manipulator target. |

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
| [CanStartManipulation](UIElements.PointerManipulator.CanStartManipulation.md) | Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements. |
| [CanStopManipulation](UIElements.PointerManipulator.CanStopManipulation.md) | Checks whether the PointerEvent is related to this Manipulator. |
