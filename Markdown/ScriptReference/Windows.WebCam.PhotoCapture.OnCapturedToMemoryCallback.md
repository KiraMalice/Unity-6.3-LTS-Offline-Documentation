---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.OnCapturedToMemoryCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.OnCapturedToMemoryCallback.html"
source_sha256: 857b3093973d79f3a63120ebbce62346debbcb57749ee3c0c4e98e458d6b8445
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).OnCapturedToMemoryCallback

## Declaration

```csharp
public delegate void OnCapturedToMemoryCallback(Windows.WebCam.PhotoCapture.PhotoCaptureResult result,
Windows.WebCam.PhotoCaptureFrame photoCaptureFrame);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | Indicates whether or not the photo was successfully captured to memory. |
| photoCaptureFrame | Contains the target texture. If available, the spatial information will be accessible through this structure as well. |

### Description

Called when a photo has been captured to memory.
