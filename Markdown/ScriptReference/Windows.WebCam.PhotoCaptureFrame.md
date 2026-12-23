---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCaptureFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCaptureFrame.html"
source_sha256: b37c4322b04837e0ca23b9a655c9dd4455e828b81f10873f9043fa295f5a726f
---

# PhotoCaptureFrame

class in
UnityEngine.Windows.WebCam

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Contains information captured from the web camera.

Information captured can include the image has well as spatial data.

### Properties

| Property | Description |
| --- | --- |
| [dataLength](Windows.WebCam.PhotoCaptureFrame-dataLength.md) | The length of the raw IMFMediaBuffer which contains the image captured. |
| [hasLocationData](Windows.WebCam.PhotoCaptureFrame-hasLocationData.md) | Specifies whether or not spatial data was captured. |
| [pixelFormat](Windows.WebCam.PhotoCaptureFrame-pixelFormat.md) | The raw image data pixel format. |

### Public Methods

| Method | Description |
| --- | --- |
| [CopyRawImageDataIntoBuffer](Windows.WebCam.PhotoCaptureFrame.CopyRawImageDataIntoBuffer.md) | Will copy the raw IMFMediaBuffer image data into a byte list. |
| [Dispose](Windows.WebCam.PhotoCaptureFrame.Dispose.md) | Disposes the PhotoCaptureFrame and any resources it uses. |
| [GetUnsafePointerToBuffer](Windows.WebCam.PhotoCaptureFrame.GetUnsafePointerToBuffer.md) | Provides a COM pointer to the native IMFMediaBuffer that contains the image data. |
| [TryGetCameraToWorldMatrix](Windows.WebCam.PhotoCaptureFrame.TryGetCameraToWorldMatrix.md) | This method will return the camera to world matrix at the time the photo was captured if location data if available. |
| [TryGetProjectionMatrix](Windows.WebCam.PhotoCaptureFrame.TryGetProjectionMatrix.md) | This method will return the projection matrix at the time the photo was captured if location data if available. |
| [UploadImageDataToTexture](Windows.WebCam.PhotoCaptureFrame.UploadImageDataToTexture.md) | This method will copy the captured image data into a user supplied texture for use in Unity. |
