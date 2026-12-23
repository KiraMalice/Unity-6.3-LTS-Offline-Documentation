---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.OnVideoCaptureResourceCreatedCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.OnVideoCaptureResourceCreatedCallback.html"
source_sha256: e6ae04dd4e77601fa5a7ac315ba792a2963c5d901873290c969188bad4d95f8e
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).OnVideoCaptureResourceCreatedCallback

## Declaration

```csharp
public delegate void OnVideoCaptureResourceCreatedCallback(Windows.WebCam.VideoCapture captureObject);
```

### Parameters

| Parameter | Description |
| --- | --- |
| captureObject | The VideoCapture instance. |

### Description

Called when a VideoCapture resource has been created.

If the instance failed to be created, the instance returned will be null.
