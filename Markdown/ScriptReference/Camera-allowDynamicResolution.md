---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-allowDynamicResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-allowDynamicResolution.html"
source_sha256: c7f91131444728ed42bec3f5590c1b34eadc500a7910bfbafa45c1c99e38451a
---

# [Camera](Camera.md).allowDynamicResolution

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool allowDynamicResolution;
```

### Description

Dynamic Resolution Scaling.

True if the camera is using Dynamic Resolution rendering and false if it is not. Even if this property is true, Dynamic Resolution is only used if also supported by the current Graphics Device.  
  
**Note:** Dynamic resolution scaling (DRS) changes camera resolution on the fly. This will reduce the GPU workload.
