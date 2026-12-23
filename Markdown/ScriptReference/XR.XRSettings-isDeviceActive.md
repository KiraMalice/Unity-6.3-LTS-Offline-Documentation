---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-isDeviceActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-isDeviceActive.html"
source_sha256: 002cab1c7c76b900e73977ea86c4f879d806f30e8894f5a58ec043a90005c2cd
---

# [XRSettings](XR.XRSettings.md).isDeviceActive

## Declaration

```csharp
public static bool isDeviceActive;
```

### Description

Read-only value that can be used to determine if the XR device is active.

When true, Unity accepts input from the device and attempts to render to the device's display or displays. Note that this returns true even if the device isn't currently rendering due to lack of user presence (refer to [CommonUsages.userPresence](XR.CommonUsages-userPresence.md)). This can become false if a device is disconnected, wasn't initialized (refer to [SubsystemManager](SubsystemManager.md) to find a display subsystem descriptor and create the subsystem from it), or the XR display subsystem is stopped.  
  
XR output is automatically mirrored to the main display (if applicable). This can be controlled with [XRSettings.showDeviceView](XR.XRSettings-showDeviceView.md).  
  
The main window is still controlled by [Screen](Screen.md) and related APIs.
