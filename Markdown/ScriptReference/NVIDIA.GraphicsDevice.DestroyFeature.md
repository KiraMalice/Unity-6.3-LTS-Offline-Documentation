---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.DestroyFeature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.DestroyFeature.html"
source_sha256: 81643ee6770128785ed2a98e41744e37678a3be9d5265fa145915ed8229855dd
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).DestroyFeature

## Declaration

```csharp
public void DestroyFeature(Rendering.CommandBuffer cmd,
NVIDIA.DLSSContext dlssContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer, you must execute the command buffer yourself at any time after this call. |
| dlssContext | The command object to destroy. |

### Description

Destroys a specific feature created with [GraphicsDevice.CreateFeature](NVIDIA.GraphicsDevice.CreateFeature.md).
