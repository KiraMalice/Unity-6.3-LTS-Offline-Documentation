---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ManipulatorActivationFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ManipulatorActivationFilter.html"
source_sha256: 0d93153d1a3a8d7b24476bfeafd4e5b0d0981843b03eff3df8dc1e8997aa6051
---

# ManipulatorActivationFilter

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Defines conditions for manipulators to respond to specific events.

```csharp
 public class ClickableTest
 {
     public void CreateClickable()
     {
         var clickable = new Clickable(() => { Debug.Log("Clicked!"); });
         clickable.activators.Add(new ManipulatorActivationFilter { button = MouseButton.LeftMouse });
         clickable.activators.Add(new ManipulatorActivationFilter { button = MouseButton.RightMouse, clickCount = 2, modifiers = EventModifiers.Control });
     }
 }
```

### Properties

| Property | Description |
| --- | --- |
| [button](UIElements.ManipulatorActivationFilter-button.md) | The button that triggers the manipulation. |
| [clickCount](UIElements.ManipulatorActivationFilter-clickCount.md) | Number of mouse clicks required to activate the manipulator. |
| [modifiers](UIElements.ManipulatorActivationFilter-modifiers.md) | Any modifier keys (ie. ctrl, alt, ...) required to trigger the manipulator. |

### Public Methods

| Method | Description |
| --- | --- |
| [Matches](UIElements.ManipulatorActivationFilter.Matches.md) | Checks whether the current mouse event satisfies the activation requirements. |
