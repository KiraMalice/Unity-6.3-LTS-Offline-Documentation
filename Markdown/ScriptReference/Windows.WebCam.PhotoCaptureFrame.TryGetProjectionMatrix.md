---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCaptureFrame.TryGetProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCaptureFrame.TryGetProjectionMatrix.html"
source_sha256: 3c82f08a8f4725581778fc17a2e42bb4432cccd4b268442a8dd2aef15f889707
---

# [PhotoCaptureFrame](Windows.WebCam.PhotoCaptureFrame.md).TryGetProjectionMatrix

## Declaration

```csharp
public bool TryGetProjectionMatrix(float nearClipPlane,
float farClipPlane,
out Matrix4x4 projectionMatrix);
```

## Declaration

```csharp
public bool TryGetProjectionMatrix(out Matrix4x4 projectionMatrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nearClipPlane | The near clip plane distance. |
| farClipPlane | The far clip plane distance. |
| projectionMatrix | A matrix to be populated by the Projection Matrix. |

### Returns

**bool**
True if a valid matrix is returned or false otherwise. This will be false if the frame has no location data.

### Description

This method will return the projection matrix at the time the photo was captured if location data if available.

If the near and far clip values are not specified, then the projection matrix returned will be the raw HoloLens projection matrix.
However if the near and far clip values are provided, they will be encoded into the returned projection matrix. The provided near
and far clip values will be validated prior to encoding them into the projection matrix. The near clip value will be set to 0.01 if the
provided value is less than 0.01. Likewise, if the far clip value is less than the near clip value then the far clip value will be set to
the near clip value plus 0.01.  
  
If location data is unavailable then the projection matrix will be set to the identity matrix.
