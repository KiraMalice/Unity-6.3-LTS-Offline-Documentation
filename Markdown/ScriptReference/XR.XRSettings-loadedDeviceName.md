---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-loadedDeviceName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-loadedDeviceName.html"
source_sha256: cb4868df6abf86656eeda63fe290260adb9b32d848282dae802112fc0c2e0283
---

# [XRSettings](XR.XRSettings.md).loadedDeviceName

## Declaration

```csharp
public static string loadedDeviceName;
```

### Description

Type of XR device that is currently loaded.

**Note:** Rendering to the device may not be happening even though it is loaded. Refer to [XRSettings.enabled](XR.XRSettings-enabled.md).  
  
In order to change the currently loaded device or reload the current device, use XRSettings.LoadDeviceByName.
