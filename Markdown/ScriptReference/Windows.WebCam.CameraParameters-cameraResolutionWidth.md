---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.CameraParameters-cameraResolutionWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.CameraParameters-cameraResolutionWidth.html"
source_sha256: 986ab07daf08324403ad001d388a240b03b1161270930f0c5868eb8ea8c5e241
---

# [CameraParameters](Windows.WebCam.CameraParameters.md).cameraResolutionWidth

## Declaration

```csharp
public int cameraResolutionWidth;
```

### Description

A valid width resolution for use with the web camera.

This value must be set to a valid width resolution supported by the intended capture mode.
For example, when using this with PhotoCapture, you will want to query [PhotoCapture.SupportedResolutions](Windows.WebCam.PhotoCapture.SupportedResolutions.md) for a valid width.
