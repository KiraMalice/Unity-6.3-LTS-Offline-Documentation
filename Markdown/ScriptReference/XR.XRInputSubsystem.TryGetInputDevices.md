---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem.TryGetInputDevices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem.TryGetInputDevices.html"
source_sha256: 731b88917576085de3d02ef28298bb1dc7f53ebcc68967816d901712a230755f
---

# [XRInputSubsystem](XR.XRInputSubsystem.md).TryGetInputDevices

## Declaration

```csharp
public bool TryGetInputDevices(List<InputDevice> devices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| devices | The list of devices reported by this subsystem. |

### Returns

**bool**
True, if the [XRInputSubsystem](XR.XRInputSubsystem.md) retrieves any devices. Returns false otherwise.

### Description

Gets a list of all connected [InputDevice](XR.InputDevice.md)s reported by this [XRInputSubsystem](XR.XRInputSubsystem.md).
