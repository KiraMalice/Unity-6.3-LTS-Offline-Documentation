---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.ExecuteDLSS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.ExecuteDLSS.html"
source_sha256: 1efdd0baeba251c7c30733a49575e986e761f6df048a206a0065b8ca37012009
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).ExecuteDLSS

## Declaration

```csharp
public void ExecuteDLSS(Rendering.CommandBuffer cmd,
NVIDIA.DLSSContext dlssContext,
ref NVIDIA.DLSSTextureTable textures);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer, you must execute the command buffer yourself at any time after this call. |
| dlssContext | The source feature context to execute. You must set the parameters for this command in the [DLSSContext](NVIDIA.DLSSContext.md) object prior to this call. |
| textures | The texture table, where inputs / outputs are specified for DLSS to execute. |

### Description

Records the execution of DLSS into a rendering command buffer. This call does not execute the command buffer, it only appends custom commands into it.
