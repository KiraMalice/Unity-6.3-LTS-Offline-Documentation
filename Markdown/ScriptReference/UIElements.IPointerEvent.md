---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPointerEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPointerEvent.html"
source_sha256: cd14d491221708f537109a98fd7e5959b33cc8d066d5d6b48a96fd711df1a1dc
---

# IPointerEvent

interface in
UnityEngine.UIElements

## Declaration

```csharp

```

### Description

This interface describes properties available to pointer events.

Refer to the [Pointer events](../Manual/UIE-Pointer-Events.md) manual page for more information and examples.

### Properties

| Property | Description |
| --- | --- |
| [actionKey](UIElements.IPointerEvent-actionKey.md) | Gets a boolean value that indicates whether the platform-specific action key is pressed. |
| [altitudeAngle](UIElements.IPointerEvent-altitudeAngle.md) | Gets the angle of the stylus relative to the surface, in radians |
| [altKey](UIElements.IPointerEvent-altKey.md) | Gets a boolean value that indicates whether the Alt key is pressed. |
| [azimuthAngle](UIElements.IPointerEvent-azimuthAngle.md) | Gets the angle of the stylus relative to the x-axis, in radians. |
| [button](UIElements.IPointerEvent-button.md) | Gets a value that indicates which mouse button was pressed or released (if any) to cause this event: 0 is the left button, 1 is the right button, 2 is the middle button. A negative value indicates that no mouse button changed state during this event. |
| [clickCount](UIElements.IPointerEvent-clickCount.md) | Gets the number of consecutive times a down-up sequence was executed in a short amount of time with the same pointer ID and button. |
| [commandKey](UIElements.IPointerEvent-commandKey.md) | Gets a boolean value that indicates whether the Windows/Cmd key is pressed. |
| [ctrlKey](UIElements.IPointerEvent-ctrlKey.md) | Gets a boolean value that indicates whether the Ctrl key is pressed. |
| [deltaPosition](UIElements.IPointerEvent-deltaPosition.md) | Gets the difference between the pointer's position during the previous pointer event and its position during the current pointer event. |
| [deltaTime](UIElements.IPointerEvent-deltaTime.md) | Gets the amount of time that has elapsed since the last recorded change in pointer values, in seconds. |
| [isPrimary](UIElements.IPointerEvent-isPrimary.md) | Gets a boolean value that indicates whether the pointer is a primary pointer. True means the pointer is a primary pointer. False means it isn't. |
| [localPosition](UIElements.IPointerEvent-localPosition.md) | Gets the pointer position in the current target's coordinate system. |
| [modifiers](UIElements.IPointerEvent-modifiers.md) | Gets flags that indicate whether modifier keys (Alt, Ctrl, Shift, Windows/Cmd) are pressed. |
| [penStatus](UIElements.IPointerEvent-penStatus.md) | Specifies the state of the pen. For example, whether the pen is in contact with the screen or tablet, whether the pen is inverted, and whether buttons are pressed. On macOS, penStatus will not reflect changes to button mappings. |
| [pointerId](UIElements.IPointerEvent-pointerId.md) | Gets the identifier of the pointer that sends the event. |
| [pointerType](UIElements.IPointerEvent-pointerType.md) | Gets the type of pointer that created the event. |
| [position](UIElements.IPointerEvent-position.md) | Gets the pointer position in the panel coordinate system. |
| [pressedButtons](UIElements.IPointerEvent-pressedButtons.md) | Gets a bitmask that describes the buttons that are currently pressed. |
| [pressure](UIElements.IPointerEvent-pressure.md) | Gets the amount of pressure currently applied by a touch. |
| [radius](UIElements.IPointerEvent-radius.md) | Gets an estimate of the radius of a touch. |
| [radiusVariance](UIElements.IPointerEvent-radiusVariance.md) | Gets the accuracy of the touch radius. |
| [shiftKey](UIElements.IPointerEvent-shiftKey.md) | Gets a boolean value that indicates whether the Shift key is pressed. |
| [tangentialPressure](UIElements.IPointerEvent-tangentialPressure.md) | Gets the pressure applied to an additional pressure-sensitive control on the stylus. |
| [tilt](UIElements.IPointerEvent-tilt.md) | Specifies the angle of the pen relative to the X and Y axis respectively, in radians. |
| [twist](UIElements.IPointerEvent-twist.md) | Gets the rotation of the stylus around its axis, in radians. |
