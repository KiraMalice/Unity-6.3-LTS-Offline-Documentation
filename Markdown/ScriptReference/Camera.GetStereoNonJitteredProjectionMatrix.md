---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetStereoNonJitteredProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetStereoNonJitteredProjectionMatrix.html"
source_sha256: e04cb75151301c57a3cd20a12fe2393f880cb137955c4d1d9c29bd43f829918c
---

# [Camera](Camera.md).GetStereoNonJitteredProjectionMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 GetStereoNonJitteredProjectionMatrix(Camera.StereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic eye whose non-jittered projection matrix needs to be returned. |

### Returns

**Matrix4x4**
The non-jittered projection matrix of the specified stereoscopic eye.

### Description

Gets the non-jittered projection matrix of a specific left or right stereoscopic eye.

If you have configured the non-jittered stereo projection matrices with [Camera.CopyStereoDeviceProjectionMatrixToNonJittered](Camera.CopyStereoDeviceProjectionMatrixToNonJittered.md), this function will return the VR device's original stereo projection matrices. If you have not used [Camera.CopyStereoDeviceProjectionMatrixToNonJittered](Camera.CopyStereoDeviceProjectionMatrixToNonJittered.md), this will return the same matrix as [Camera.GetStereoProjectionMatrix](Camera.GetStereoProjectionMatrix.md).  
  
Use [Camera.GetStereoProjectionMatrix](Camera.GetStereoProjectionMatrix.md) to get the jittered stereo projection matrices.  
  
For descriptions of jittered projection rendering see: [Camera.nonJitteredProjectionMatrix](Camera-nonJitteredProjectionMatrix.md).
