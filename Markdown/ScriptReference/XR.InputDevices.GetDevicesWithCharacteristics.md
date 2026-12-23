---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputDevices.GetDevicesWithCharacteristics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputDevices.GetDevicesWithCharacteristics.html"
source_sha256: 22297b45b2405d2c3c8b9a45598c93d38a977f00679fc913553d8185fea4fa82
---

# [InputDevices](XR.InputDevices.md).GetDevicesWithCharacteristics

## Declaration

```csharp
public static void GetDevicesWithCharacteristics(XR.InputDeviceCharacteristics desiredCharacteristics,
List<InputDevice> inputDevices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| desiredCharacteristics | A bitwise combination of the characteristics you are looking for. |
| inputDevices | A List<InputDevice> object to receive the available input devices. |

### Description

Gets the list of active XR input devices that match the specified [InputDeviceCharacteristics](XR.InputDeviceCharacteristics.md).

This function finds any input devices available to the XR Subsystem that match the specified [InputDeviceCharacteristics](XR.InputDeviceCharacteristics.md) bitmask exactly and inserts them into the `inputDevices` list. The function does not include devices that only provide some of the desired characteristics or capabilities.  
  
The inputDevices list is cleared before any new elements are added.  
  
The characteristics are a bitmask, and so you can use the | operator in order to search for multiple characteristics at once.

```csharp
using UnityEngine;
using UnityEngine.XR;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        InputDeviceCharacteristics leftTrackedControllerFilter = InputDeviceCharacteristics.Controller | InputDeviceCharacteristics.TrackedDevice | InputDeviceCharacteristics.Left, leftHandedControllers;

        List<InputDevice> foundControllers = new List<InputDevice>();
        InputDevices.GetDevicesWithCharacteristics(leftTrackedControllerFilter, foundControllers);
    }
}
```
