---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.StartRecordingAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.StartRecordingAsync.html"
source_sha256: 02037ecd14cdb116a8a29f76504ddc7a40b5e39539472040c4219004992af63c
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).StartRecordingAsync

## Declaration

```csharp
public void StartRecordingAsync(string filename,
Windows.WebCam.VideoCapture.OnStartedRecordingVideoCallback onStartedRecordingVideoCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| filename | The name of the video to be recorded to. |
| onStartedRecordingVideoCallback | Invoked as soon as the video recording begins. |

### Description

Asynchronously records a video from the web camera to the file system.
