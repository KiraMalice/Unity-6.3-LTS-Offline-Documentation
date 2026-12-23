---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-enabled.html"
source_sha256: 1c4975549ef4e276f18859ded1dcc4474502ffeb66542149ecdb56290c612681
---

# [XRSettings](XR.XRSettings.md).enabled

## Declaration

```csharp
public static bool enabled;
```

### Description

Indicates whether Unity loaded and initialized the XR display subsystem.

Treat this property as read-only. Its setter is deprecated and produces a compiler warning, and later versions of Unity make it a compilation error. To start or stop XR at runtime, call Start or Stop on an [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) instance instead. In a project that uses the XR Plug-in Management package, manage the loader lifecycle through that package rather than calling these methods directly.  
  
This property reports the loaded state, not the running state. It stays true after you stop the display subsystem, and becomes false only when Unity destroys that subsystem. To test whether XR is currently running, use [XRSettings.isDeviceActive](XR.XRSettings-isDeviceActive.md).
