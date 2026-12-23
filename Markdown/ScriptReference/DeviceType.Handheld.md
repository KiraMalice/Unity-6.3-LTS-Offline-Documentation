---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DeviceType.Handheld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DeviceType.Handheld.html"
source_sha256: a2cc0dcecefada694c217c64a6a060876ff5f562b0b351345c7b688a39eb265d
---

# [DeviceType](DeviceType.md).Handheld

## Declaration

```csharp

```

### Description

A handheld device, like a mobile phone, a tablet, or a gaming handheld.

```csharp
//Attach this script to a GameObject
//This script checks what device type the Application is running on and outputs this to the console

using UnityEngine;

public class DeviceTypeExample : MonoBehaviour
{
    //This is the Text for the Label at the top of the screen
    string m_DeviceType;

    void Update()
    {
//Output the device type to the console window
        Debug.Log("Device type : " + m_DeviceType);

        //Check if the device running this is a console
        if (SystemInfo.deviceType == DeviceType.Console)
        {
            //Change the text of the label
            m_DeviceType = "Console";
        }

        //Check if the device running this is a desktop
        if (SystemInfo.deviceType == DeviceType.Desktop)
        {
            m_DeviceType = "Desktop";
        }

        //Check if the device running this is a handheld
        if (SystemInfo.deviceType == DeviceType.Handheld)
        {
            m_DeviceType = "Handheld";
        }

        //Check if the device running this is unknown
        if (SystemInfo.deviceType == DeviceType.Unknown)
        {
            m_DeviceType = "Unknown";
        }
    }
}
```
