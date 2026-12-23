---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.CameraParameters-cameraResolutionHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.CameraParameters-cameraResolutionHeight.html"
source_sha256: 1f8eec3c5fda9cd3c929bc191937fc13a83448c26f9319477d1410e6bc28beea
---

# [CameraParameters](Windows.WebCam.CameraParameters.md).cameraResolutionHeight

## Declaration

```csharp
public int cameraResolutionHeight;
```

### Description

A valid height resolution for use with the web camera.

This value must be set to a valid height resolution supported by the intended capture mode.
For example, when using this with PhotoCapture, you will want to query [PhotoCapture.SupportedResolutions](Windows.WebCam.PhotoCapture.SupportedResolutions.md) for a valid height.
