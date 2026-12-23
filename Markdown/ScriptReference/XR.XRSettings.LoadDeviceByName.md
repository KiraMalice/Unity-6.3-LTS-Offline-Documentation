---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.LoadDeviceByName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.LoadDeviceByName.html"
source_sha256: 87866a405dc5c3a465aecb4d71accfd899036fb53bf3b7df0931c2655a1c98c7
---

**Method group is Obsolete**

# [XRSettings](XR.XRSettings.md).LoadDeviceByName

## Declaration

```csharp
Obsolete 


public static void LoadDeviceByName(string deviceName);
```

## Declaration

```csharp
Obsolete 


public static void LoadDeviceByName(string[] prioritizedDeviceNameList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| deviceName | Name of the device from [XRSettings.supportedDevices](XR.XRSettings-supportedDevices.md). |
| prioritizedDeviceNameList | Prioritized list of device names from [XRSettings.supportedDevices](XR.XRSettings-supportedDevices.md). |

### Description

Loads the requested device at the beginning of the next frame.

A list of supported devices which can be passed into this method can be obtained from [XRSettings.supportedDevices](XR.XRSettings-supportedDevices.md).  
  
In order to check for success, check [XRSettings.loadedDeviceName](XR.XRSettings-loadedDeviceName.md) on the next frame.  
  
This function will try to initialize only the device(s) passed in, it will not fall back to other devices in the [XRSettings.supportedDevices](XR.XRSettings-supportedDevices.md) list. You can pass a list of values to fall back to other devices on failure. If no device could be initialized, it will fall back to [XRSettings.loadedDeviceName](XR.XRSettings-loadedDeviceName.md) as an empty string and set [XRSettings.enabled](XR.XRSettings-enabled.md) to false.  
  
You can disable XR by loading an empty string deviceName.  
  
After loading a device, you may want to enable it with [XRSettings.enabled](XR.XRSettings-enabled.md).  
  
**Note:** Some VR Devices do not support reloading when already active. You should make sure to check the currently loaded device and only load the new device if it is different.

```csharp
// Run in split-screen mode
using System;
using System.Collections;
using UnityEngine;
using UnityEngine.XR;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(LoadDevice("Split"));
    }

    IEnumerator LoadDevice(string newDevice)
    {
        if (String.Compare(XRSettings.loadedDeviceName, newDevice, true) != 0)
        {
            XRSettings.LoadDeviceByName(newDevice);
            yield return null;
            XRSettings.enabled = true;
        }
    }
}
```
