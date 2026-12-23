---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IMouseEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IMouseEvent.html"
source_sha256: c859345b1ace816506451f7db039ce51b760eb5ebe4b7343516328f617dbf72b
---

# IMouseEvent

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

Interface for mouse events.

Refer to the [Mouse events](../Manual/UIE-Mouse-Events.md) manual page for more information and examples.

### Properties

| Property | Description |
| --- | --- |
| [actionKey](UIElements.IMouseEvent-actionKey.md) | Returns true if the platform-specific action key is pressed. |
| [altKey](UIElements.IMouseEvent-altKey.md) | Return true if the Alt key is pressed. |
| [button](UIElements.IMouseEvent-button.md) | A value that indicates which mouse button was pressed or released (if any) to cause this event: 0 is the left button, 1 is the right button, 2 is the middle button. A negative value indicates that no mouse button changed state during this event. |
| [clickCount](UIElements.IMouseEvent-clickCount.md) | The number of times a button is pressed consecutively. |
| [commandKey](UIElements.IMouseEvent-commandKey.md) | Return true if the Windows/Command key is pressed. |
| [ctrlKey](UIElements.IMouseEvent-ctrlKey.md) | Return true if the Ctrl key is pressed. |
| [localMousePosition](UIElements.IMouseEvent-localMousePosition.md) | The mouse position in the current target coordinate system. |
| [modifiers](UIElements.IMouseEvent-modifiers.md) | Flag set holding the pressed modifier keys (Alt, Ctrl, Shift, Windows/Command). |
| [mouseDelta](UIElements.IMouseEvent-mouseDelta.md) | Gets the difference between the mouse's position during the previous mouse event and its position during the current mouse event. |
| [mousePosition](UIElements.IMouseEvent-mousePosition.md) | The mouse position in the panel coordinate system. |
| [pressedButtons](UIElements.IMouseEvent-pressedButtons.md) | A bitmask that describes the currently pressed buttons. |
| [shiftKey](UIElements.IMouseEvent-shiftKey.md) | Return true if the Shift key is pressed. |
