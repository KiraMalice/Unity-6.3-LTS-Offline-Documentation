---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsDeviceVendor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsDeviceVendor.html"
source_sha256: 806c049aee5da35908517d2972e46baa541560b7d46b6b8597416556e91167ce
---

# [SystemInfo](SystemInfo.md).graphicsDeviceVendor

## Declaration

```csharp
public static string graphicsDeviceVendor;
```

### Description

The vendor of the graphics device (Read Only).

This is the vendor of user's graphics card, as reported by the graphics driver.  
  
Additional resources: [SystemInfo.graphicsDeviceName](SystemInfo-graphicsDeviceName.md), [SystemInfo.graphicsDeviceVersion](SystemInfo-graphicsDeviceVersion.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints using the following format - "ATI Technologies Inc." on MacBook Pro running Mac OS X 10.4.8
        print(SystemInfo.graphicsDeviceVendor);
    }
}
```
