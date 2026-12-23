---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevice.html"
source_sha256: 9c7cd2a0f1289e2e08cd0c1830f3c44e18d3db106ced4aab42f3ca774e00bbc9
---

# InputDevice

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Defines an input device in the XR input subsystem.

To retrieve input features or route haptic feedback to XR input devices, specify an [XRNode](XR.XRNode.md) as the destination. Use [XRNode.LeftHand](XR.XRNode.LeftHand.md) and [XRNode.RightHand](XR.XRNode.RightHand.md) to send haptic data to left or right devices. You can send haptic data either as an impulse or as a buffer of raw bytes that is played back through the haptic device. You can stop haptic output or query the device for its buffered capabilities at any time.

### Properties

| Property | Description |
| --- | --- |
| [characteristics](XR.InputDevice-characteristics.md) | Read Only. A bitmask of enumerated flags describing the characteristics of this InputDevice. |
| [isValid](XR.InputDevice-isValid.md) | Read Only. True if the device is currently a valid input device; otherwise false. |
| [manufacturer](XR.InputDevice-manufacturer.md) | The manufacturer of the connected Input Device. |
| [name](XR.InputDevice-name.md) | Read Only. The name of the device in the XR system. This is a platform provided unique identifier for the device. |
| [serialNumber](XR.InputDevice-serialNumber.md) | The serial number of the connected Input Device. Blank if no serial number is available. |
| [subsystem](XR.InputDevice-subsystem.md) | Gets the XRInputSubsystem that reported this InputDevice. |

### Public Methods

| Method | Description |
| --- | --- |
| [SendHapticBuffer](XR.InputDevice.SendHapticBuffer.md) | Sends a raw buffer of haptic data to the device. |
| [SendHapticImpulse](XR.InputDevice.SendHapticImpulse.md) | Sends a haptic impulse to a device. |
| [StopHaptics](XR.InputDevice.StopHaptics.md) | Stop all haptic playback for a device. |
| [TryGetFeatureUsages](XR.InputDevice.TryGetFeatureUsages.md) | Gets a list of all the input feature usages available on this device. For example, "Trigger" or "Device Position". |
| [TryGetFeatureValue](XR.InputDevice.TryGetFeatureValue.md) | Retrieves information about the input feature specified by the Usage parameter. Those functions which take a time parameter allow querying for that feature at a particular point in time |
| [TryGetHapticCapabilities](XR.InputDevice.TryGetHapticCapabilities.md) | Gets the haptic capabilities of the device. |
