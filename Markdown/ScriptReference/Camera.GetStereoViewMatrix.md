---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetStereoViewMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetStereoViewMatrix.html"
source_sha256: 445ae5253e7492dd300b62fad9db53b5fa7291b9a60a95da5ccb02414919566c
---

# [Camera](Camera.md).GetStereoViewMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 GetStereoViewMatrix(Camera.StereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic eye whose view matrix needs to be returned. |

### Returns

**Matrix4x4**
The view matrix of the specified stereoscopic eye.

### Description

Gets the left or right view matrix of a specific stereoscopic eye.

By default, the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) sets the view to the matrix provided by the XR provider plug-in. You can change the view matrix for a stereo eye with [Camera.SetStereoViewMatrix](Camera.SetStereoViewMatrix.md) and revert both eyes back to the default view with [Camera.ResetStereoViewMatrices](Camera.ResetStereoViewMatrices.md).  
  
In Play mode, the view matrix for a stereo eye can be reported as the identity matrix for the first few frames until the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) is ready to render.  
  
Additional resources: [XRDisplaySubsystem.XRRenderParameter.view](XR.XRDisplaySubsystem.XRRenderParameter-view.md).
