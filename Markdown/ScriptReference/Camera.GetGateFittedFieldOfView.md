---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetGateFittedFieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetGateFittedFieldOfView.html"
source_sha256: a53555a3bbe6a3f9e58362b397b3bb4170f99772cf5f6a31adc1dbb9dc3aa9c2
---

# [Camera](Camera.md).GetGateFittedFieldOfView

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public float GetGateFittedFieldOfView();
```

### Returns

**float**
Returns the effective vertical field of view.

### Description

Retrieves the effective vertical field of view of the camera, including GateFit.
Fitting the sensor gate and the resolution gate has an impact on the final field of view. If the sensor gate aspect ratio is the same as the resolution gate aspect ratio or if the camera is not in physical mode, then this method returns the same value as the fieldofview property.
