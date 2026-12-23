---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.CreateAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.CreateAsync.html"
source_sha256: c016ee531a31cc8249973ea6423079f368aae955ed18496a30f0acf0251452ad
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).CreateAsync

## Declaration

```csharp
public static void CreateAsync(Windows.WebCam.PhotoCapture.OnCaptureResourceCreatedCallback onCreatedCallback);
```

## Declaration

```csharp
public static void CreateAsync(bool showHolograms,
Windows.WebCam.PhotoCapture.OnCaptureResourceCreatedCallback onCreatedCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| showHolograms | Will allow you to capture holograms in your photo. |
| onCreatedCallback | This callback will be invoked when the PhotoCapture instance is created and ready to be used. |

### Description

Asynchronously creates an instance of a PhotoCapture object that can be used to capture photos.

If the instance failed to be created, the instance returned will be null.
Capturing holograms is currently disabled therefore the showHolograms parameter will be ignored.
