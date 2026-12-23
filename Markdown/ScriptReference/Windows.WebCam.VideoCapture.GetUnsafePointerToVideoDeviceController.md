---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.GetUnsafePointerToVideoDeviceController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.GetUnsafePointerToVideoDeviceController.html"
source_sha256: aa94fba3f224a90470bed697eae78e71f2637d7618f825d33e7dfe0e03316d72
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).GetUnsafePointerToVideoDeviceController

## Declaration

```csharp
public IntPtr GetUnsafePointerToVideoDeviceController();
```

### Returns

**IntPtr**
A native COM pointer to the IVideoDeviceController.

### Description

Provides a COM pointer to the native IVideoDeviceController.

This method provides direct access to the native COM IVideoDeviceController object. Please use caution when calling this method. The IVideoDeviceController object allows you to control the device settings on the camera.
  
Please note that a reference will be added to the IVideoDeviceController COM pointer each time this method is invoked.
  
The caller is responsible for releasing each instance of the COM pointer.  
  
For more information, see Microsoft documentation on the [WinRT IVideoDeviceController object](https://docs.microsoft.com/en-us/uwp/api/Windows.Media.Devices.VideoDeviceController).
