---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices.html"
source_sha256: b4412e478b00403ba6e1991974b54ca0d8844dccc596418c7209640d4cdff790
---

# InputDevices

class in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

An interface for accessing devices in the XR input subsytem.

To route haptic feedback to XR input devices, specify an [XRNode](XR.XRNode.md) as the destination. This interface provides access to input devices using an XRNode. For example, use the use [XRNode.LeftHand](XR.XRNode.LeftHand.md) and [XRNode.RightHand](XR.XRNode.RightHand.md) to access the left or right devices.

### Static Methods

| Method | Description |
| --- | --- |
| [GetDeviceAtXRNode](XR.InputDevices.GetDeviceAtXRNode.md) | Gets the input device at a given XRNode endpoint. |
| [GetDevices](XR.InputDevices.GetDevices.md) | Gets a list of active input devices available to the XR Input Subsystem. |
| [GetDevicesAtXRNode](XR.InputDevices.GetDevicesAtXRNode.md) | Gets a list of active input devices available to the XR Input Subsystem at a given XRNode endpoint. |
| [GetDevicesWithCharacteristics](XR.InputDevices.GetDevicesWithCharacteristics.md) | Gets the list of active XR input devices that match the specified InputDeviceCharacteristics. |

### Events

| Event | Description |
| --- | --- |
| [deviceConfigChanged](XR.InputDevices-deviceConfigChanged.md) | Defines the delegate to use to register events when an InputDevice's configuration changes. |
| [deviceConnected](XR.InputDevices-deviceConnected.md) | Defines the delegate to use to register events when an InputDevice is connected. |
| [deviceDisconnected](XR.InputDevices-deviceDisconnected.md) | Defines the delegate to use to register events when an InputDevice is disconnected. |
