---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCaptureFrame.UploadImageDataToTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCaptureFrame.UploadImageDataToTexture.html"
source_sha256: a62cadb6e39026ad375742c853cbcdb1b67dedb8a5b0a129be04c407076e2e7d
---

# [PhotoCaptureFrame](Windows.WebCam.PhotoCaptureFrame.md).UploadImageDataToTexture

## Declaration

```csharp
public void UploadImageDataToTexture(Texture2D targetTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetTexture | The target texture that the captured image data will be copied to. |

### Description

This method will copy the captured image data into a user supplied texture for use in Unity.

You may only use this method if you specified the **BGRA32** format in your [CameraParameters](Windows.WebCam.CameraParameters.md).
Keep in mind that this operation will happen on the main thread and therefore be slow. The captured image will also appear
flipped on the HoloLens. You can reorient the image by using a custom shader.
