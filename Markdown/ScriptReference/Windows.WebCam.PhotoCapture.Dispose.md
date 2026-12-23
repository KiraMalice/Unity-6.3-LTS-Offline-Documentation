---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.Dispose.html"
source_sha256: 00389dff9f1cca5f83f8106cf1366a7cb1a605121912cf8cba98c57b2e821c13
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Dispose must be called to shutdown the PhotoCapture instance.

If your PhotoCapture instance successfully called [PhotoCapture.StartPhotoModeAsync](Windows.WebCam.PhotoCapture.StartPhotoModeAsync.md), you must make sure that you call [PhotoCapture.StopPhotoModeAsync](Windows.WebCam.PhotoCapture.StopPhotoModeAsync.md) before disposing your PhotoCapture instance.
