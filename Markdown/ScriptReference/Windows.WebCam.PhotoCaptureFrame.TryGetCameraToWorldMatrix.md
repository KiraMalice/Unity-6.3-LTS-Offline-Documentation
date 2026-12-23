---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCaptureFrame.TryGetCameraToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCaptureFrame.TryGetCameraToWorldMatrix.html"
source_sha256: 965c58b9e3f6dba35e7b69d83d13749b4bf4ffc6cd4aba308d31781160cfe3ac
---

# [PhotoCaptureFrame](Windows.WebCam.PhotoCaptureFrame.md).TryGetCameraToWorldMatrix

## Declaration

```csharp
public bool TryGetCameraToWorldMatrix(out Matrix4x4 cameraToWorldMatrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cameraToWorldMatrix | A matrix to be populated by the Camera to world Matrix. |

### Returns

**bool**
True if a valid matrix is returned or false otherwise. This will be false if the frame has no location data.

### Description

This method will return the camera to world matrix at the time the photo was captured if location data if available.

If location data is unavailable then the camera to world matrix will be set to the identity matrix.
