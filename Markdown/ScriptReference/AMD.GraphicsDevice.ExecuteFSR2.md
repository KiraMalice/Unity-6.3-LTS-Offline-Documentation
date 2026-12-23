---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.ExecuteFSR2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.ExecuteFSR2.html"
source_sha256: 8cc660c1dce58d2ad09c928f0c82942895129781db9cce33076cdcde06691b8e
---

# [GraphicsDevice](AMD.GraphicsDevice.md).ExecuteFSR2

## Declaration

```csharp
public void ExecuteFSR2(Rendering.CommandBuffer cmd,
AMD.FSR2Context fsr2Context,
ref AMD.FSR2TextureTable textures);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer. You must execute the command buffer yourself at any time after this call. |
| fsr2Context | The source feature context to execute. You must set the parameters for this command in the [FSR2Context](AMD.FSR2Context.md) object prior to this call. |
| textures | The collection of textures represented by [FSR2TextureTable](AMD.FSR2TextureTable.md), where inputs/outputs are specified for the FSR 2.0 pass to execute. |

### Description

Records the execution of the FSR2 pass into a rendering command buffer. This call does not execute the command buffer, it only appends custom commands into it.
