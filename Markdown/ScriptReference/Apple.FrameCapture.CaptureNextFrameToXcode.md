---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Apple.FrameCapture.CaptureNextFrameToXcode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Apple.FrameCapture.CaptureNextFrameToXcode.html"
source_sha256: ac0424c038c35c305ae000bfeef05059eddf2fcc71377fc76770a9925c7cf5b2
---

# [FrameCapture](Apple.FrameCapture.md).CaptureNextFrameToXcode

## Declaration

```csharp
public static void CaptureNextFrameToXcode();
```

### Description

Begin capture to Xcode at the beginning of the next frame, and end it at the end of the next frame.

This is the same as calling [FrameCapture.BeginCaptureToXcode](Apple.FrameCapture.BeginCaptureToXcode.md) and [FrameCapture.EndCapture](Apple.FrameCapture.EndCapture.md), but with implicit boundaries at the start and end of the frame.
