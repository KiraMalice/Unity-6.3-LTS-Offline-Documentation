---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DeviceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DeviceType.html"
source_sha256: 1dc2d5e41ade9e9e5a84a07955ff974cda4a95d7960c0b985749ae0e33aeb12b
---

# DeviceType

enumeration

## Declaration

```csharp

```

### Description

Enumeration for [SystemInfo.deviceType](SystemInfo-deviceType.md), denotes a coarse grouping of kinds of devices.

**Universal Windows Platform**: tablets are treated as desktop machines, thus [DeviceType.Handheld](DeviceType.Handheld.md) will only be returned for Windows Phones and IoT family devices.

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

### Properties

| Property | Description |
| --- | --- |
| [Unknown](DeviceType.Unknown.md) | Device type is unknown. You should never see this in practice. |
| [Handheld](DeviceType.Handheld.md) | A handheld device, like a mobile phone, a tablet, or a gaming handheld. |
| [Console](DeviceType.Console.md) | A stationary gaming console. |
| [Desktop](DeviceType.Desktop.md) | Desktop or laptop computer. |
