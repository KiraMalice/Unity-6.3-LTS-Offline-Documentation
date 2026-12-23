---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamKind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamKind.html"
source_sha256: c00acfc759bdf047c9dddd0742b813ba5ea32241b95afd7ac1d3c543d58b57d1
---

# WebCamKind

enumeration

## Declaration

```csharp

```

### Description

Enum representing the different types of web camera device.

On iOS devices, the [WebCamDevice.kind](WebCamDevice-kind.md) is reported directly by the hardware.
On Android devices, the hardware does not report this value, so Unity determines the [WebCamDevice.kind](WebCamDevice-kind.md) by calculating the [Equivalent Focal Length](https://en.wikipedia.org/wiki/35_mm_equivalent_focal_length) from a calculation based on the reported focal length and matrix size. Therefore, on some Android devices, the default camera may be detected as [WebCamKind.UltraWideAngle](WebCamKind.UltraWideAngle.md) or [WebCamKind.Telephoto](WebCamKind.Telephoto.md).
As there is currently no web API that returns the focal length of a webcam device, the WebGL applications always return [WebCamDevice.kind](WebCamDevice-kind.md) as WideAngle.  
  
Additional resources: [WebCamDevice.kind](WebCamDevice-kind.md).

### Properties

| Property | Description |
| --- | --- |
| [Unknown](WebCamKind.Unknown.md) | The camera type is unknown. |
| [WideAngle](WebCamKind.WideAngle.md) | Wide angle (default) camera. |
| [Telephoto](WebCamKind.Telephoto.md) | A Telephoto camera device. These devices have a longer focal length than a wide-angle camera. |
| [ColorAndDepth](WebCamKind.ColorAndDepth.md) | Camera which supports synchronized color and depth data (currently these are only dual back and true depth cameras on latest iOS devices). |
| [UltraWideAngle](WebCamKind.UltraWideAngle.md) | Ultra wide angle camera. These devices have a shorter focal length than a wide-angle camera. |
