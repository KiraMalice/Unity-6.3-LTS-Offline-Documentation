---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.StopRecordingAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.StopRecordingAsync.html"
source_sha256: a005b0c724e36e3159088cc8be172b9da3c20fbf317b55acfb194a40e31d89b9
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).StopRecordingAsync

## Declaration

```csharp
public void StopRecordingAsync(Windows.WebCam.VideoCapture.OnStoppedRecordingVideoCallback onStoppedRecordingVideoCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| onStoppedRecordingVideoCallback | Invoked as soon as video recording has finished. |

### Description

Asynchronously stops recording a video from the web camera to the file system.

Call this method only after the callback passed to [VideoCapture.StartRecordingAsync](Windows.WebCam.VideoCapture.StartRecordingAsync.md) reports a successful result. If the instance isn't recording, the operation results in an error and passes an unsuccessful result to the callback.
