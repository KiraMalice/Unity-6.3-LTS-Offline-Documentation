---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.CopyStereoDeviceProjectionMatrixToNonJittered.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.CopyStereoDeviceProjectionMatrixToNonJittered.html"
source_sha256: 139508609bc56ce2b12125892be342f202321124882fbb7bc0824f0cf105f816
---

# [Camera](Camera.md).CopyStereoDeviceProjectionMatrixToNonJittered

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public void CopyStereoDeviceProjectionMatrixToNonJittered(Camera.StereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic eye whose non-jittered projection matrix will be sourced from the VR SDK. |

### Description

Sets the non-jittered projection matrix, sourced from the VR SDK.

With traditional rendering, the application is responsible for generating the non-jittered and jittered projection matrices.
However, in VR rendering, the projection matrices are sourced from the VR SDK.
Therefore, if the intention is to jitter the VR projection matrices, that would indicate the non-jittered projection matrices are the ones provided by the VR SDK.
This API provides this functionality by copying the VR SDK projection matrices directly into the non-jittered stereo projection matrix set.  
  
Use Camera.GetNonJitteredStereoProjectionMatrix to get the non-jittered stereo projection matrices.  
  
Use [Camera.SetStereoProjectionMatrix](Camera.SetStereoProjectionMatrix.md) and [Camera.GetStereoProjectionMatrix](Camera.GetStereoProjectionMatrix.md) to set and get the jittered stereo projection matrices, respectively.  
  
For descriptions of jittered projection rendering see: [Camera.nonJitteredProjectionMatrix](Camera-nonJitteredProjectionMatrix.md).
