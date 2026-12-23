---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDeviceDebugView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDeviceDebugView.html"
source_sha256: 72bc6cd99ef83c0681fad446c3bd0ade592f1635bb51b9347498771c5d5f5f7f
---

# GraphicsDeviceDebugView

class in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Represents a memory snapshot of the current feature states. The memory of the arrays/buffers in this struct are tied to the lifetime of the debug view. Additional resources: [GraphicsDevice.CreateDebugView](NVIDIA.GraphicsDevice.CreateDebugView.md), [GraphicsDevice.UpdateDebugView](NVIDIA.GraphicsDevice.UpdateDebugView.md) and [GraphicsDevice.DeleteDebugView](NVIDIA.GraphicsDevice.DeleteDebugView.md).

### Properties

| Property | Description |
| --- | --- |
| [deviceVersion](NVIDIA.GraphicsDeviceDebugView-deviceVersion.md) | The version that corresponds to Unity's host plugin NVUnityPlugin. |
| [ngxVersion](NVIDIA.GraphicsDeviceDebugView-ngxVersion.md) | The current version id of the official internal NV NGX library. This version can change if you swap the DLLs for DLSS. |
