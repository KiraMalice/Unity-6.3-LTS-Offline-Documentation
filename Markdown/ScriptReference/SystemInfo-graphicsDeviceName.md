---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsDeviceName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsDeviceName.html"
source_sha256: 4c1cc95e0fbc54470ffa5f4e57dfa0c67160075f50085ddcd9126b625ee9a9ed
---

# [SystemInfo](SystemInfo.md).graphicsDeviceName

## Declaration

```csharp
public static string graphicsDeviceName;
```

### Description

The name of the graphics device (Read Only).

This is the name of user's graphics card, as reported by the graphics driver.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints using the following format - "ATI Radeon X1600 OpenGL Engine" on MacBook Pro running Mac OS X 10.4.8
        print(SystemInfo.graphicsDeviceName);
    }
}
```

Note that the same graphics card can be reported by different names depending on the operating system,
driver and so on. If you want to reliably identify some specific card, use [SystemInfo.graphicsDeviceID](SystemInfo-graphicsDeviceID.md)
[SystemInfo.graphicsDeviceVendorID](SystemInfo-graphicsDeviceVendorID.md).  
  
Additional resources: [SystemInfo.graphicsDeviceID](SystemInfo-graphicsDeviceID.md), [SystemInfo.graphicsDeviceVendor](SystemInfo-graphicsDeviceVendor.md), [SystemInfo.graphicsDeviceVersion](SystemInfo-graphicsDeviceVersion.md).
