---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ResetStereoViewMatrices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ResetStereoViewMatrices.html"
source_sha256: cb10703df140ff614a54d55811887456ce2639af2e6def8282a38d80e36f0d54
---

# [Camera](Camera.md).ResetStereoViewMatrices

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void ResetStereoViewMatrices();
```

### Description

Reset the camera to using the Unity computed view matrices for all stereoscopic eyes.

If you set custom view matrices with [Camera.SetStereoViewMatrix](Camera.SetStereoViewMatrix.md), this method reverts the camera back to using view matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).
