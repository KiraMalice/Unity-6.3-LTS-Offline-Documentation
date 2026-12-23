---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices-deviceDisconnected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices-deviceDisconnected.html"
source_sha256: afb8bf199ccec5e393a8cb2d0a2e4d7ecb6e0af3bebb693dac054962889a07a7
---

# [InputDevices](XR.InputDevices.md).deviceDisconnected

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The [InputDevice](XR.InputDevice.md) that just disconnected. |

### Description

Defines the delegate to use to register events when an [InputDevice](XR.InputDevice.md) is disconnected.

This delegate allows you to receive device disconnection events, so you know when the list of devices changes.  
  
**Note**: InputDevice.IsValid will be false for the passed-in device, and the only device data available will be [InputDevice.name](XR.InputDevice-name.md), InputDevice.role, and comparison against other InputDevice objects.
