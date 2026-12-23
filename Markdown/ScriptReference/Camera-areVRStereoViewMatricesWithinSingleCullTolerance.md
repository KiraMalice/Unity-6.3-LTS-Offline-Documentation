---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-areVRStereoViewMatricesWithinSingleCullTolerance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-areVRStereoViewMatricesWithinSingleCullTolerance.html"
source_sha256: 158f43d5971ba4c2701423754c0bdff6ed4defee490970628f12fff275ae19a2
---

# [Camera](Camera.md).areVRStereoViewMatricesWithinSingleCullTolerance

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool areVRStereoViewMatricesWithinSingleCullTolerance;
```

### Description

Determines whether the stereo view matrices are suitable to allow for a single pass cull.

If the stereo view matrices are set manually by calling [Camera.SetStereoViewMatrix](Camera.SetStereoViewMatrix.md), then the Camera will use this check to determine whether the matrices are similar enough to enable single pass culling, which is more performant. The matrices need to point in the same direction as the center eye and be within eye distance apart.  
  
 If this check fails, then  
• The camera performs a separate cull for each eye.  
• Shadows cannot be shared between the eyes.  
• Single-pass rendering cannot be used.  
  
 Additional resources: [Camera.SetStereoViewMatrix](Camera.SetStereoViewMatrix.md)
