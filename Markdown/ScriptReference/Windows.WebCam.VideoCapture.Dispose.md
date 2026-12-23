---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.Dispose.html"
source_sha256: 10cf3815491a57c5370d1202505b307b7ed3969c62b92a242a2753ab99cfec7d
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

You must call Dispose to shutdown the VideoCapture instance and release the underlying WinRT objects.

If your VideoCapture instance successfully called [VideoCapture.StartVideoModeAsync](Windows.WebCam.VideoCapture.StartVideoModeAsync.md), you must make sure that you call [VideoCapture.StopVideoModeAsync](Windows.WebCam.VideoCapture.StopVideoModeAsync.md) before disposing your VideoCapture instance. If a recording is in progress when Dispose is called, the output file will be corrupted and unusable.  
  
**Note:** Exiting PlayMode in the Editor will automatically Dispose all VideoCapture instances regardless of their current state.
