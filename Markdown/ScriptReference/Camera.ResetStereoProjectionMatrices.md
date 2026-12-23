---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.ResetStereoProjectionMatrices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.ResetStereoProjectionMatrices.html"
source_sha256: 1765e298406710bd87e96c6362ae2f7e9252a57c905328cfb07fd2fe81de8a37
---

# [Camera](Camera.md).ResetStereoProjectionMatrices

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void ResetStereoProjectionMatrices();
```

### Description

Reset the camera to using the Unity computed projection matrices for all stereoscopic eyes.

If you set custom projection matrices with [Camera.SetStereoProjectionMatrix](Camera.SetStereoProjectionMatrix.md), this method reverts the camera back to using projection matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).
