---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.CreateAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.CreateAsync.html"
source_sha256: ef12c73855cca1949666bab327c13fd34da5c22f5e5249f97513ce6dea97bbec
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).CreateAsync

## Declaration

```csharp
public static void CreateAsync(Windows.WebCam.VideoCapture.OnVideoCaptureResourceCreatedCallback onCreatedCallback);
```

## Declaration

```csharp
public static void CreateAsync(bool showHolograms,
Windows.WebCam.VideoCapture.OnVideoCaptureResourceCreatedCallback onCreatedCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| showHolograms | Allows capturing holograms in your video. |
| onCreatedCallback | This callback will be invoked when the VideoCapture instance is created and ready to be used. |

### Description

Asynchronously creates an instance of a VideoCapture object that can be used to record videos from the web camera to disk.

If the instance failed to be created, the instance returned will be null.
