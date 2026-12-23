---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.UpdateDebugView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.UpdateDebugView.html"
source_sha256: da4c187f278a067aee6831e7fb672238c184171be5eefd5b79db42f371eb5c72
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).UpdateDebugView

## Declaration

```csharp
public void UpdateDebugView(NVIDIA.GraphicsDeviceDebugView debugView);
```

### Parameters

| Parameter | Description |
| --- | --- |
| debugView | The object to update. You must create this using [GraphicsDevice.CreateDebugView](NVIDIA.GraphicsDevice.CreateDebugView.md) before you call this function. |

### Description

Updates a snapshpot of the debug information for the view object passed.
