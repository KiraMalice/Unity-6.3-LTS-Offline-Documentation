---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCapture.GetUnsafePointerToVideoDeviceController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCapture.GetUnsafePointerToVideoDeviceController.html"
source_sha256: b5c4c3bd6a04c78c64111b6537ad26c5a0048d795cb79664f340ecf359da85e5
---

# [PhotoCapture](Windows.WebCam.PhotoCapture.md).GetUnsafePointerToVideoDeviceController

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
  
For more information about the WinRT IVideoDeviceController object, please vist <https://msdn.microsoft.com/en-us/library/windows/apps/windows.media.devices.videodevicecontroller.aspx>
