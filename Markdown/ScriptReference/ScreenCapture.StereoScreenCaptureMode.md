---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScreenCapture.StereoScreenCaptureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScreenCapture.StereoScreenCaptureMode.html"
source_sha256: 840e215638b702eec66282762afe3c30eda3c92088c2c1c0fde71faa4314b10b
---

# StereoScreenCaptureMode

enumeration

## Declaration

```csharp

```

### Description

Enumeration specifying the eye texture to capture when using ScreenCapture.CaptureScreenshot and when stereo rendering is enabled.

The CaptureScreenshot method will default to StereoScreenCaptureMode.LeftEye. When captured in stereo mode, the resolution of the screenshot will be the size of the game window on the main display.

### Properties

| Property | Description |
| --- | --- |
| [LeftEye](ScreenCapture.StereoScreenCaptureMode.LeftEye.md) | The Left Eye is captured. This is the default setting for the CaptureScreenshot method. |
| [RightEye](ScreenCapture.StereoScreenCaptureMode.RightEye.md) | The Right Eye is captured. |
| [BothEyes](ScreenCapture.StereoScreenCaptureMode.BothEyes.md) | Both the left and right eyes are captured and composited into one image. |
| [MotionVectors](ScreenCapture.StereoScreenCaptureMode.MotionVectors.md) | Both the left and right eyes are captured and composited into one image, showing the motion vectors. |
