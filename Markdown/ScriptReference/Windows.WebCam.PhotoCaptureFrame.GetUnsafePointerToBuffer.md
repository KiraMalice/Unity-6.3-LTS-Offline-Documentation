---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.PhotoCaptureFrame.GetUnsafePointerToBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.PhotoCaptureFrame.GetUnsafePointerToBuffer.html"
source_sha256: 99c8b491088e1127b94b74f09fc902df13854f8a523c97e9bd9c6bac024afb8d
---

# [PhotoCaptureFrame](Windows.WebCam.PhotoCaptureFrame.md).GetUnsafePointerToBuffer

## Declaration

```csharp
public IntPtr GetUnsafePointerToBuffer();
```

### Returns

**IntPtr**
A native COM pointer to the IMFMediaBuffer which contains the image data.

### Description

Provides a COM pointer to the native IMFMediaBuffer that contains the image data.

This method provides very low level access to the native COM IMFMediaBuffer object. Therefore
care and caution should be applied when using this method.
  
Please note that each time this method is invoked, an added reference will be applied to the IMFMediaBuffer COM pointer.
  
The caller is responsible for releasing each instance of the COM pointer.  
  
For more information about the WinRT IMFMediaBuffer object, please visit <https://msdn.microsoft.com/en-us/library/windows/desktop/ms696261(v=vs.85).aspx>
