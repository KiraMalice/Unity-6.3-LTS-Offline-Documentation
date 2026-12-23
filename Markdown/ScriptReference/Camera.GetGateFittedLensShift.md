---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetGateFittedLensShift.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetGateFittedLensShift.html"
source_sha256: 0416874719f0dd56e0deb883ca042617e1c530ba80ad84ff2cf69505b1a83825
---

# [Camera](Camera.md).GetGateFittedLensShift

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector2 GetGateFittedLensShift();
```

### Returns

**Vector2**
Returns the effective lens shift value.

### Description

Retrieves the effective lens offset of the camera, including GateFit.
Fitting the sensor gate and the resolution gate has an impact on the final obliqueness of the projection. If the sensor gate aspect ratio is the same as the resolution gate aspect ratio, then this method returns the same value as the lenshift property. If the camera is not in physical mode, then this methods returns Vector2.zero.
