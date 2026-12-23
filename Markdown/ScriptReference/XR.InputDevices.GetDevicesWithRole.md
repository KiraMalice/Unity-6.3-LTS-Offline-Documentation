---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices.GetDevicesWithRole.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices.GetDevicesWithRole.html"
source_sha256: c44e420a251f212e305b3a19a22e487afb118092846c2edfbec909b2df883d20
---

**Method group is Obsolete**

# [InputDevices](XR.InputDevices.md).GetDevicesWithRole

## Declaration

```csharp
Obsolete 


public static void GetDevicesWithRole(XR.InputDeviceRole role,
List<InputDevice> inputDevices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| role | [InputDeviceRole](XR.InputDeviceRole.md) that is defined for the devices returned. |
| inputDevices | A List of type InputDevices to receive the available input devices. |

### Description

Gets a list of active input devices available to the XR Input Subsystem that match the specified role.
