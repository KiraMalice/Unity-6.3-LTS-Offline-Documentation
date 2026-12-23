---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.FrameCapture.CaptureNextFrameToFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.FrameCapture.CaptureNextFrameToFile.html"
source_sha256: cddaf6fd11806519d44561d781ca0b32de417a9fa205df0361c08061909aac59
---

# [FrameCapture](Apple.FrameCapture.md).CaptureNextFrameToFile

## Declaration

```csharp
public static void CaptureNextFrameToFile(string path);
```

### Description

Begin capture to the specified file at the beginning of the next frame, and end it at the end of the next frame.

This is the same as calling [FrameCapture.BeginCaptureToFile](Apple.FrameCapture.BeginCaptureToFile.md) and [FrameCapture.EndCapture](Apple.FrameCapture.EndCapture.md), but with implicit boundaries at the start and end of the frame.
