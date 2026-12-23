---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.StartPhotoModeAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.StartPhotoModeAsync.html"
source_sha256: e78b8f24871383a0ea34b9878f1f0b0dd9789513adbf54561ef09034cbc401fc
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).StartPhotoModeAsync

## Declaration

```csharp
public void StartPhotoModeAsync(Windows.WebCam.CameraParameters setupParams,
Windows.WebCam.PhotoCapture.OnPhotoModeStartedCallback onPhotoModeStartedCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| setupParams | The various settings that should be applied to the web camera. |
| onPhotoModeStartedCallback | This callback will be invoked once photo mode has been activated. |

### Description

Asynchronously starts photo mode.

Activates the web camera with the various settings specified in [CameraParameters](Windows.WebCam.CameraParameters.md). Only one PhotoCapture instance can start the photo mode at any given time. After starting the photo mode, you make take photos via [PhotoCapture.TakePhotoAsync](Windows.WebCam.PhotoCapture.TakePhotoAsync.md). While in photo mode, more power will be consumed so make sure that you call [PhotoCapture.StopPhotoModeAsync](Windows.WebCam.PhotoCapture.StopPhotoModeAsync.md) when you are done taking photos.
