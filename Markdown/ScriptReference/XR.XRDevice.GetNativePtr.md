---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDevice.GetNativePtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDevice.GetNativePtr.html"
source_sha256: 143854bac282b24dda71882fc27667819de9cf69f760e4909817289e4fec9915
---

**Method group is Obsolete**

# [XRDevice](XR.XRDevice.md).GetNativePtr

## Declaration

```csharp
Obsolete 


public static IntPtr GetNativePtr();
```

### Returns

**IntPtr**
The native pointer to the XR device.

### Description

This method returns an IntPtr representing the native pointer to the XR device if one is available, otherwise the value will be IntPtr.Zero.

This native pointer can be used along with other plugins or extensions to access additional details or functionality related to the XR device.
