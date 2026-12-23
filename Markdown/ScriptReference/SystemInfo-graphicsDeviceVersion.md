---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-graphicsDeviceVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-graphicsDeviceVersion.html"
source_sha256: d97b9328e4fbfa44c294fe03c24ebe45771ed1f2d95415ecee40a9e5edc90fac
---

# [SystemInfo](SystemInfo.md).graphicsDeviceVersion

## Declaration

```csharp
public static string graphicsDeviceVersion;
```

### Description

The graphics API type and driver version used by the graphics device (Read Only).

Returns a string identifying low-level graphics API kind and driver version. In most
cases when you need to detect which graphics API is being used it is much easier to
use [SystemInfo.graphicsDeviceType](SystemInfo-graphicsDeviceType.md).  
  
In case of OpenGL API, the returned string will contain "`OpenGL`" followed by
version in "`major.minor`" format, followed by full version string in square brackets.  
  
In case of Direct3D9 API, the returned string will contain "`Direct3D 9.0c`" followed
by driver name and version in square brackets.  
  
In case of Direct3D11 API, the returned string will contain "`Direct3D 11.0`" followed
by feature level in square brackets.  
  
Additional resources: [SystemInfo.graphicsDeviceType](SystemInfo-graphicsDeviceType.md), [SystemInfo.graphicsDeviceName](SystemInfo-graphicsDeviceName.md), [SystemInfo.graphicsDeviceVendor](SystemInfo-graphicsDeviceVendor.md).

```csharp
using UnityEngine;
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Prints "OpenGL 2.0 [2.0 ATI-1.4.40]" on MacBook Pro running Mac OS X 10.4.8
        // Prints "Direct3D 9.0c [atiumdag.dll 7.14.10.471]" on MacBook Pro running Windows Vista
        print(SystemInfo.graphicsDeviceVersion);
    }
}
```
