---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.StartVideoModeAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.StartVideoModeAsync.html"
source_sha256: c6992010a12f23e7c69826313711a8d04fa2e80c84d9a40b62db1df67d2e943e
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).StartVideoModeAsync

## Declaration

```csharp
public void StartVideoModeAsync(Windows.WebCam.CameraParameters setupParams,
Windows.WebCam.VideoCapture.AudioState audioState,
Windows.WebCam.VideoCapture.OnVideoModeStartedCallback onVideoModeStartedCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| setupParams | The various settings that should be applied to the web camera. |
| audioState | Indicates how audio should be recorded. |
| onVideoModeStartedCallback | This callback will be invoked once video mode has been activated. |

### Description

Asynchronously starts video mode.

Activates the web camera with the settings specified in [CameraParameters](Windows.WebCam.CameraParameters.md). Only one VideoCapture instance can start the video mode at any given time. After starting the video mode, you can record videos via [VideoCapture.StartRecordingAsync](Windows.WebCam.VideoCapture.StartRecordingAsync.md). Video mode can impact performance, so make sure to call [VideoCapture.StopVideoModeAsync](Windows.WebCam.VideoCapture.StopVideoModeAsync.md) when you are done recording.
