---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings.StereoRenderingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings.StereoRenderingMode.html"
source_sha256: 97bdc42c8e0b30696cc975cf50ef74a9be5687a702a632334f42d818d0cd7120
---

# StereoRenderingMode

enumeration

## Declaration

```csharp

```

### Description

Enum type signifying the different stereo rendering modes available.

To find out what the current stereo rendering mode used in your Unity project at runtime, use [XRSettings.stereoRenderingMode](XR.XRSettings-stereoRenderingMode.md). This method returns a value of type StereoRenderingMode.

### Properties

| Property | Description |
| --- | --- |
| [MultiPass](XR.XRSettings.StereoRenderingMode.MultiPass.md) | This is the reference stereo rendering path for VR. |
| [SinglePass](XR.XRSettings.StereoRenderingMode.SinglePass.md) | This is a faster rendering path for VR than XRSettings.StereoRenderingMode.MultiPass. |
| [SinglePassInstanced](XR.XRSettings.StereoRenderingMode.SinglePassInstanced.md) | This is an optimized version of the XRSettings.StereoRenderingMode.SinglePass mode. |
| [SinglePassMultiview](XR.XRSettings.StereoRenderingMode.SinglePassMultiview.md) | This is a OpenGL optimized version of the XRSettings.StereoRenderingMode.SinglePassInstanced mode. |
