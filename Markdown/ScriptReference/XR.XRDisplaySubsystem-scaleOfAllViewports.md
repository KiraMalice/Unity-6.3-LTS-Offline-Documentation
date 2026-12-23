---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-scaleOfAllViewports.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-scaleOfAllViewports.html"
source_sha256: fa271146cf31dd8894a27d55c0793aa9e6e4ec1b29c4f612267480f93d6204d3
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).scaleOfAllViewports

## Declaration

```csharp
public float scaleOfAllViewports;
```

### Description

Controls how much of the allocated display texture should be used for rendering.

Valid range is 0.0 to 1.0. This value can be changed at runtime without reallocating textures, which makes it useful for dynamically adjusting render resolution. Changes to this value take effect the next time the scene begins rendering (after LateUpdate).  
  
Some display providers might ignore this value or clamp it.
To fetch the applied viewport scale currently in use, check [XRDisplaySubsystem.appliedViewportScale](XR.XRDisplaySubsystem-appliedViewportScale.md)   
  
This value is not supported with the legacy deferred renderer. If you attempt to change the value in the presence of camera that uses deferred rendering, Unity will ignore it and log a warning.
