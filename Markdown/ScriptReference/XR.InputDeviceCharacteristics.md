---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDeviceCharacteristics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDeviceCharacteristics.html"
source_sha256: ee157559607df79440ab188977fcca22cc2f538c77824b462dd6d44fcb4170ea
---

# InputDeviceCharacteristics

enumeration

## Declaration

```csharp

```

### Description

A set of bit flags describing [InputDevice](XR.InputDevice.md) characteristics.

The XR system combines the **InputDeviceFlags** members into the [InputDevice.characteristics](XR.InputDevice-characteristics.md) bitmask to describe the characteristics and capabilities of an input device. You can also pass a bitwise combination of flags from this enumeration to [InputDevices.GetDevicesWithCharacteristics](XR.InputDevices.GetDevicesWithCharacteristics.md) to get a list of devices with specific characteristics. For example, you could use the following to get the right-hand controller:  
  
`(InputDeviceCharacteristics.HeldInHand | InputDeviceCharacteristics.Right)`.

### Properties

| Property | Description |
| --- | --- |
| [None](XR.InputDeviceCharacteristics.None.md) | A default value specifying no flags. |
| [HeadMounted](XR.InputDeviceCharacteristics.HeadMounted.md) | The InputDevice is attached to the head. |
| [Camera](XR.InputDeviceCharacteristics.Camera.md) | The InputDevice has a camera and associated camera tracking information. |
| [HeldInHand](XR.InputDeviceCharacteristics.HeldInHand.md) | The InputDevice is held in the user's hand. Typically, a tracked controller. |
| [HandTracking](XR.InputDeviceCharacteristics.HandTracking.md) | The InputDevice provides hand tracking information via a Hand input feature. |
| [EyeTracking](XR.InputDeviceCharacteristics.EyeTracking.md) | The InputDevice provides eye tracking information via an Eyes input feature. |
| [TrackedDevice](XR.InputDeviceCharacteristics.TrackedDevice.md) | The InputDevice provides 3DOF or 6DOF tracking data. |
| [Controller](XR.InputDeviceCharacteristics.Controller.md) | The InputDevice is a game controller. |
| [TrackingReference](XR.InputDeviceCharacteristics.TrackingReference.md) | The InputDevice is an unmoving reference object used to locate and track other objects in the world. |
| [Left](XR.InputDeviceCharacteristics.Left.md) | The InputDevice is associated with the left side of the user. |
| [Right](XR.InputDeviceCharacteristics.Right.md) | The InputDevice is associated with the right side of the user. |
| [Simulated6DOF](XR.InputDeviceCharacteristics.Simulated6DOF.md) | The InputDevice reports software approximated, positional data. |
