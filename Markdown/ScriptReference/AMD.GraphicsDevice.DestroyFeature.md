---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.DestroyFeature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.DestroyFeature.html"
source_sha256: c8226ffca88089a815ffc19e1f99ff418d814b0cb5d6ad07fe01ae676a064559
---

# [GraphicsDevice](AMD.GraphicsDevice.md).DestroyFeature

## Declaration

```csharp
public void DestroyFeature(Rendering.CommandBuffer cmd,
AMD.FSR2Context fsrContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer. You must execute the command buffer yourself at any time after this call. |
| fsrContext | The command object to destroy. |

### Description

Destroys a specific FSR2Context created with GraphicsDevice.CreateFeature.
