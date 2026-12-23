---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input.html"
source_sha256: 6a340390d5ba10f237c748030c4409038e03940174dde50b152af800e3a230ea
---

# Input

class in
UnityEngine

/

Implemented in:[UnityEngine.InputLegacyModule](UnityEngine.InputLegacyModule.md)

## Declaration

```csharp

```

### Description

Interface into the Legacy Input system.

**Note**: The `Input` class is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the [new Input System](https://docs.unity3d.com/Packages/com.unity.inputsystem@latest/index.html) package.  
  
[KeyCode](KeyCode.md) maps to physical keys only if "Use Physical Keys" is enabled in [Input Manager settings](../Manual/class-InputManager.md), otherwise it maps to layout and platform dependent key mapping. Starting from 2022.1 "Use Physical Keys" is enabled by default.  
  
Use this class to read the axes set up in the [Conventional Game Input](../Manual/ConventionalGameInput.md), and to access multi-touch/accelerometer data on mobile devices.  
  
To read an axis use [Input.GetAxis](Input.GetAxis.md) with one of the following default axes:
"Horizontal" and "Vertical" are mapped to joystick, `A`, `W`, `S`, `D` and the arrow keys.
"Mouse X" and "Mouse Y" are mapped to the mouse delta.
"Fire1", "Fire2" "Fire3" are mapped to `Ctrl`, `Alt`, `Cmd` keys and three mouse or joystick buttons.
New input axes can be added. See [Input Manager](../Manual/class-InputManager.md) for this.  
  
If you are using input for any kind of movement behaviour use [Input.GetAxis](Input.GetAxis.md).
It gives you smoothed and configurable input that can be mapped to a keyboard, joystick or mouse.
Use [Input.GetButton](Input.GetButton.md) for action-like events only. Do not use it for movement. [Input.GetAxis](Input.GetAxis.md) will make the script code smaller and simpler.  
  
**Note:** [Input](Input.md) flags are not reset until `Update`. You should make all the [Input](Input.md) calls in the `Update` Loop.  
  
Additional resources: [KeyCode](KeyCode.md) which lists all of the key press, mouse and joystick options.  
  
**Mobile Devices:**  
  
iOS and Android devices are capable of tracking multiple fingers touching the screen simultaneously.
You can access data on the status of each finger touching screen during the last frame by using the [Input.touches](Input-touches.md) property array.  
  
As a device moves, its accelerometer hardware reports linear acceleration changes along the three primary axes in three-dimensional space.
You can use this data to detect both the current orientation of the device (relative to the ground) and any immediate changes to that orientation.  
  
Acceleration along each axis is reported directly by the hardware as G-force values.
A value of 1.0 represents a load of about +1g along a given axis while a value of -1.0 represents -1g.
If you hold the device upright (with the home button at the bottom) in front of you, the X axis is positive along the right,
the Y axis is positive directly up, and the Z axis is positive pointing toward you.  
  
You can use the [Input.acceleration](Input-acceleration.md) property to get the accelerometer reading.
You can also use the [Input.deviceOrientation](Input-deviceOrientation.md) property to get a discrete evaluation of the device's orientation in three-dimensional space.
Detecting a change in orientation can be useful if you want to create game behaviors when the user rotates the device to hold it differently.  
  
Note that the accelerometer hardware can be polled more than once per frame.
To access all accelerometer samples since the last frame, you can use the [Input.accelerationEvents](Input-accelerationEvents.md) property array.
This can be useful when reconstructing player motions, feeding acceleration data into a predictor, or implementing other precise motion analysis.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public void Update()
    {
        if (Input.GetButtonDown("Fire1"))
        {
            Debug.Log(Input.mousePosition);
        }
    }
}
```

This component relates to legacy methods for drawing UI textures and images to
the screen. You should instead use UI system. This is also
unrelated to the IMGUI system.

### Static Properties

| Property | Description |
| --- | --- |
| [acceleration](Input-acceleration.md) | Last measured linear acceleration of a device in three-dimensional space. (Read Only) |
| [accelerationEventCount](Input-accelerationEventCount.md) | Number of acceleration measurements which occurred during last frame. |
| [accelerationEvents](Input-accelerationEvents.md) | Returns list of acceleration measurements which occurred during the last frame. (Read Only) (Allocates temporary variables). |
| [anyKey](Input-anyKey.md) | Is any key or mouse button currently held down? (Read Only) |
| [anyKeyDown](Input-anyKeyDown.md) | Returns true the first frame the user hits any key or mouse button. (Read Only) |
| [backButtonLeavesApp](Input-backButtonLeavesApp.md) | Should Back button quit the application? |
| [compass](Input-compass.md) | Property for accessing compass (handheld devices only). (Read Only) |
| [compensateSensors](Input-compensateSensors.md) | This property controls if input sensors should be compensated for screen orientation. |
| [compositionCursorPos](Input-compositionCursorPos.md) | The current text input position used by IMEs to open windows. |
| [compositionString](Input-compositionString.md) | The current IME composition string being typed by the user. |
| [deviceOrientation](Input-deviceOrientation.md) | Device physical orientation as reported by OS. (Read Only) |
| [gyro](Input-gyro.md) | Returns default gyroscope. |
| [imeCompositionMode](Input-imeCompositionMode.md) | Controls enabling and disabling of IME input composition. |
| [imeIsSelected](Input-imeIsSelected.md) | Does the user have an IME keyboard input source selected? |
| [inputString](Input-inputString.md) | Returns the keyboard input entered this frame. (Read Only) |
| [location](Input-location.md) | Property for accessing device location (handheld devices only). (Read Only) |
| [mousePosition](Input-mousePosition.md) | The current mouse position in pixel coordinates. (Read Only). |
| [mousePositionDelta](Input-mousePositionDelta.md) | The current mouse position delta in pixel coordinates. (Read Only). |
| [mousePresent](Input-mousePresent.md) | Indicates if a mouse device is detected. |
| [mouseScrollDelta](Input-mouseScrollDelta.md) | The current mouse scroll delta. (Read Only) |
| [multiTouchEnabled](Input-multiTouchEnabled.md) | Property indicating whether the system handles multiple touches. |
| [penEventCount](Input-penEventCount.md) | Returns the number of queued pen events that can be accessed by calling [[GetPenEvent()]]. |
| [simulateMouseWithTouches](Input-simulateMouseWithTouches.md) | Enables/Disables mouse simulation with touches. By default this option is enabled. |
| [stylusTouchSupported](Input-stylusTouchSupported.md) | Returns true when Stylus Touch is supported by a device or platform. |
| [touchCount](Input-touchCount.md) | Number of touches. Guaranteed not to change throughout the frame. (Read Only) |
| [touches](Input-touches.md) | Returns list of objects representing status of all touches during last frame. (Read Only) (Allocates temporary variables). |
| [touchPressureSupported](Input-touchPressureSupported.md) | Bool value which let's users check if touch pressure is supported. |
| [touchSupported](Input-touchSupported.md) | Returns whether the device on which application is currently running supports touch input. |

### Static Methods

| Method | Description |
| --- | --- |
| [ClearLastPenContactEvent](Input.ClearLastPenContactEvent.md) | Clears the last stored pen event. Calling this function may impact event handling for UIToolKit elements. |
| [GetAccelerationEvent](Input.GetAccelerationEvent.md) | Returns specific acceleration measurement which occurred during last frame. (Does not allocate temporary variables). |
| [GetAxis](Input.GetAxis.md) | Returns the value of the virtual axis identified by axisName. |
| [GetAxisRaw](Input.GetAxisRaw.md) | Returns the value of the virtual axis identified by axisName with no smoothing filtering applied. |
| [GetButton](Input.GetButton.md) | Returns true while the virtual button identified by buttonName is held down. |
| [GetButtonDown](Input.GetButtonDown.md) | Returns true during the frame the user pressed down the virtual button identified by buttonName. |
| [GetButtonUp](Input.GetButtonUp.md) | Returns true the first frame the user releases the virtual button identified by buttonName. |
| [GetJoystickNames](Input.GetJoystickNames.md) | Retrieves a list of input device names corresponding to the index of an Axis configured within Input Manager. |
| [GetKey](Input.GetKey.md) | Returns true while the user holds down the key identified by name. |
| [GetKeyDown](Input.GetKeyDown.md) | Returns true during the frame the user starts pressing down the key identified by name. |
| [GetKeyUp](Input.GetKeyUp.md) | Returns true during the frame the user releases the key identified by name. |
| [GetLastPenContactEvent](Input.GetLastPenContactEvent.md) | Returns the PenData for the last stored pen up or down event. |
| [GetMouseButton](Input.GetMouseButton.md) | Returns whether the given mouse button is held down. |
| [GetMouseButtonDown](Input.GetMouseButtonDown.md) | Returns true during the frame the user pressed the given mouse button. |
| [GetMouseButtonUp](Input.GetMouseButtonUp.md) | Returns true during the frame the user releases the given mouse button. |
| [GetPenEvent](Input.GetPenEvent.md) | Returns the PenData for the pen event at the given index in the pen event queue. |
| [GetTouch](Input.GetTouch.md) | Call Input.GetTouch to obtain a Touch struct. |
| [IsJoystickPreconfigured](Input.IsJoystickPreconfigured.md) | Determine whether a particular joystick model has been preconfigured by Unity. (Linux-only). |
| [ResetInputAxes](Input.ResetInputAxes.md) | Resets all input. After ResetInputAxes all axes return to 0 and all buttons return to 0 for one frame. |
| [ResetPenEvents](Input.ResetPenEvents.md) | Clears the pen event queue. |
