---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices.GetDeviceAtXRNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices.GetDeviceAtXRNode.html"
source_sha256: d39d6a2d2f0d2acdfd7bc89faaf5aa376ee91f18c45f21af8f096f2f58f2a57a
---

# [InputDevices](XR.InputDevices.md).GetDeviceAtXRNode

## Declaration

```csharp
public static XR.InputDevice GetDeviceAtXRNode(XR.XRNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The XRNode that owns the requested device. |

### Returns

**InputDevice**
An [InputDevice](XR.InputDevice.md) at this [[XR.XRNode].

### Description

Gets the input device at a given [XRNode](XR.XRNode.md) endpoint.

If there is no device at the specified endpoint, the method returns an InputDevice on which a call to InputDevice.IsValid returns false.
