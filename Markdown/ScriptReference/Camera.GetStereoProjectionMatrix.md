---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.GetStereoProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.GetStereoProjectionMatrix.html"
source_sha256: 444a189f1fd21a2e4c8de755cca3bbd94529e4bddce910db78039808e3c6342d
---

# [Camera](Camera.md).GetStereoProjectionMatrix

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Matrix4x4 GetStereoProjectionMatrix(Camera.StereoscopicEye eye);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eye | Specifies the stereoscopic eye whose projection matrix needs to be returned. |

### Returns

**Matrix4x4**
The projection matrix of the specified stereoscopic eye.

### Description

Gets the projection matrix of a specific left or right stereoscopic eye.

By default, the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) sets the projection to the matrix provided by the XR provider plug-in. You can change the projection matrix for an eye with [Camera.SetStereoProjectionMatrix](Camera.SetStereoProjectionMatrix.md) and revert both eyes back to the default projection with [Camera.ResetStereoProjectionMatrices](Camera.ResetStereoProjectionMatrices.md).  
  
In Play mode, the projection matrix for an eye can be reported as the identity matrix for the first few frames until the [XRDisplaySubsystem](XR.XRDisplaySubsystem.md) is ready to render.  
  
Additional resources: [XRDisplaySubsystem.XRRenderParameter.projection](XR.XRDisplaySubsystem.XRRenderParameter-projection.md).
