---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.SetStereoProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.SetStereoProjectionMatrix.html"
source_sha256: f4b092dbe292b124e3496aaeab3ed3362e069260c7b0154537c4301ed4323ec7
---

# [Camera](Camera.md).SetStereoProjectionMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void SetStereoProjectionMatrix(Camera.StereoscopicEye eye,
Matrix4x4 matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic eye whose projection matrix needs to be set. |
| matrix | The matrix to be set. |

### Description

Sets a custom projection matrix for a specific stereoscopic eye.

In general, you should use the projection matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) for accurate stereoscopic rendering. However, when needed for specific scenarios, you can override the projection matrices to achieve specific effects. For example, you would need to set custom projection and view matrices to implement binoculars in VR.  
  
Call [Camera.ResetStereoProjectionMatrices](Camera.ResetStereoProjectionMatrices.md) to revert the camera back to using the projection matrices provided by the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) .
