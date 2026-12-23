---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.html"
source_sha256: 9853b17a5ac0ee1401d8ec2fd90263823853e451318c176a143b186a11745317
---

# PhotoCapture

class in
UnityEngine.Windows.WebCam

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Captures a photo from the web camera and stores it in memory or on disk.

Demonstrates how to take a photo using the PhotoCapture functionality and display it on a Unity GameObject.

```csharp
using UnityEngine;
using System.Collections;
using System.Linq;
using UnityEngine.Windows.WebCam;

public class PhotoCaptureExample : MonoBehaviour
{
    PhotoCapture photoCaptureObject = null;
    Texture2D targetTexture = null;

    // Use this for initialization
    void Start()
    {
        Resolution cameraResolution = PhotoCapture.SupportedResolutions.OrderByDescending((res) => res.width * res.height).First();
        targetTexture = new Texture2D(cameraResolution.width, cameraResolution.height);

        // Create a PhotoCapture object
        PhotoCapture.CreateAsync(false, delegate(PhotoCapture captureObject) {
            photoCaptureObject = captureObject;
            CameraParameters cameraParameters = new CameraParameters();
            cameraParameters.hologramOpacity = 0.0f;
            cameraParameters.cameraResolutionWidth = cameraResolution.width;
            cameraParameters.cameraResolutionHeight = cameraResolution.height;
            cameraParameters.pixelFormat = CapturePixelFormat.BGRA32;

            // Activate the camera
            photoCaptureObject.StartPhotoModeAsync(cameraParameters, delegate(PhotoCapture.PhotoCaptureResult result) {
                // Take a picture
                photoCaptureObject.TakePhotoAsync(OnCapturedPhotoToMemory);
            });
        });
    }

    void OnCapturedPhotoToMemory(PhotoCapture.PhotoCaptureResult result, PhotoCaptureFrame photoCaptureFrame)
    {
        // Copy the raw image data into our target texture
        photoCaptureFrame.UploadImageDataToTexture(targetTexture);

        // Create a gameobject that we can apply our texture to
        GameObject quad = GameObject.CreatePrimitive(PrimitiveType.Quad);
        Renderer quadRenderer = quad.GetComponent<Renderer>() as Renderer;
        quadRenderer.material = new Material(Shader.Find("Unlit/Texture"));

        quad.transform.parent = this.transform;
        quad.transform.localPosition = new Vector3(0.0f, 0.0f, 3.0f);

        quadRenderer.material.SetTexture("_MainTex", targetTexture);

        // Deactivate our camera
        photoCaptureObject.StopPhotoModeAsync(OnStoppedPhotoMode);
    }

    void OnStoppedPhotoMode(PhotoCapture.PhotoCaptureResult result)
    {
        // Shutdown our photo capture resource
        photoCaptureObject.Dispose();
        photoCaptureObject = null;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [SupportedResolutions](Windows.WebCam.PhotoCapture.SupportedResolutions.md) | A list of all the supported device resolutions for taking pictures. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.WebCam.PhotoCapture.Dispose.md) | Dispose must be called to shutdown the PhotoCapture instance. |
| [GetUnsafePointerToVideoDeviceController](Windows.WebCam.PhotoCapture.GetUnsafePointerToVideoDeviceController.md) | Provides a COM pointer to the native IVideoDeviceController. |
| [StartPhotoModeAsync](Windows.WebCam.PhotoCapture.StartPhotoModeAsync.md) | Asynchronously starts photo mode. |
| [StopPhotoModeAsync](Windows.WebCam.PhotoCapture.StopPhotoModeAsync.md) | Asynchronously stops photo mode. |
| [TakePhotoAsync](Windows.WebCam.PhotoCapture.TakePhotoAsync.md) | Asynchronously captures a photo from the web camera and saves it to disk. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateAsync](Windows.WebCam.PhotoCapture.CreateAsync.md) | Asynchronously creates an instance of a PhotoCapture object that can be used to capture photos. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnCapturedToDiskCallback](Windows.WebCam.PhotoCapture.OnCapturedToDiskCallback.md) | Called when a photo has been saved to the file system. |
| [OnCapturedToMemoryCallback](Windows.WebCam.PhotoCapture.OnCapturedToMemoryCallback.md) | Called when a photo has been captured to memory. |
| [OnCaptureResourceCreatedCallback](Windows.WebCam.PhotoCapture.OnCaptureResourceCreatedCallback.md) | Called when a PhotoCapture resource has been created. |
| [OnPhotoModeStartedCallback](Windows.WebCam.PhotoCapture.OnPhotoModeStartedCallback.md) | Called when photo mode has been started. |
| [OnPhotoModeStoppedCallback](Windows.WebCam.PhotoCapture.OnPhotoModeStoppedCallback.md) | Called when photo mode has been stopped. |
