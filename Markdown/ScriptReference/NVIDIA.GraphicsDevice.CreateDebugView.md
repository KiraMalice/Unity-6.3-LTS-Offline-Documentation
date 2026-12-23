---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.CreateDebugView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.CreateDebugView.html"
source_sha256: fbc8ca148af03b78e300ec78c94521255c9b9e1f4d59d9d443aa566ce77d6437
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).CreateDebugView

## Declaration

```csharp
public NVIDIA.GraphicsDeviceDebugView CreateDebugView();
```

### Returns

**GraphicsDeviceDebugView**
Returns an object of type [GraphicsDeviceDebugView](NVIDIA.GraphicsDeviceDebugView.md). This object contains a snapshot of the debug information of the device..

### Description

Creates an object containing debug information of the device.

It is best practice to call this function once per application instantiation. If you call this function, you must call [GraphicsDevice.DeleteDebugView](NVIDIA.GraphicsDevice.DeleteDebugView.md) during application destruction. Additional resources: [GraphicsDevice.UpdateDebugView](NVIDIA.GraphicsDevice.UpdateDebugView.md).
