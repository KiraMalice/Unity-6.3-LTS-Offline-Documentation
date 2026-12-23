---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices.GetDevicesAtXRNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices.GetDevicesAtXRNode.html"
source_sha256: ffed9bdb83ff3c8258dc8d37e79376f13d20af8a9bc4114b84fba77ca8b58a63
---

# [InputDevices](XR.InputDevices.md).GetDevicesAtXRNode

## Declaration

```csharp
public static void GetDevicesAtXRNode(XR.XRNode node,
List<InputDevice> inputDevices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The XRNode that owns the requested device. |
| inputDevices | A List of type InputDevices to receive the available input devices. |

### Description

Gets a list of active input devices available to the XR Input Subsystem at a given [XRNode](XR.XRNode.md) endpoint.
