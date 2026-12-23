---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.ConfigureFoveatedRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.ConfigureFoveatedRendering.html"
source_sha256: 08532f396a8f5d7fe8d34c4af618250dee7598105c0e4971b6327532987bde8f
---

# [CommandBuffer](Rendering.CommandBuffer.md).ConfigureFoveatedRendering

## Declaration

```csharp
public void ConfigureFoveatedRendering(IntPtr platformData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformData | The native pointer from [XRDisplaySubsystem.XRRenderPass.foveatedRenderingInfo](XR.XRDisplaySubsystem.XRRenderPass-foveatedRenderingInfo.md). |

### Description

Adds a command to configure foveated rendering.

The scriptable render pipeline must call this method for each XR rendering pass.
