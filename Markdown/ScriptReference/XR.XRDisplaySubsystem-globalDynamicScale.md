---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-globalDynamicScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-globalDynamicScale.html"
source_sha256: f8ec42bcf16bce6524340165201c20e4b864ef44c47653f45998f6159cfd9f37
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).globalDynamicScale

## Declaration

```csharp
public float globalDynamicScale;
```

### Description

The current scale factor applied to dynamically scalable eye textures when XR dynamic resolution is active.

The scale factor is determined by the device and can change from frame to frame. If hardware dynamic resolution is turned off or not supported by the device, the scale factor is 1.0.  
  
Normally, dynamic resolution is handled automatically by the render pipeline. If you are implementing a custom pipeline or custom render pass, then your implementation must handle dynamic scaling of eye textures appropriately.
