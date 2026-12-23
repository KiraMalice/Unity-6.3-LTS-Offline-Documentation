---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetFoveatedRenderingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetFoveatedRenderingMode.html"
source_sha256: 5503896ab0cc0f28bced9b3a78a59126b54419f6262b1cf3de75a1344a432ade
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetFoveatedRenderingMode

## Declaration

```csharp
public void SetFoveatedRenderingMode(Rendering.FoveatedRenderingMode foveatedRenderingMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| foveatedRenderingMode | The mode to set. |

### Description

Adds a command to set the mode to use for foveated rendering.

Before using this command, the scriptable render pipeline must call [CommandBuffer.ConfigureFoveatedRendering](Rendering.CommandBuffer.ConfigureFoveatedRendering.md). For compatibility with all device, it is recomended to call this before changing render targets because some device will not allow changes during a render pass. To know if you can call this function between rendertarget changes you can check the Rendering.FoveatedRenderingCaps.ModeChangeOnlyBeforeRenderTargetSet flag. If this flag is disabled you can also change the foveation mode between each drawcall.
