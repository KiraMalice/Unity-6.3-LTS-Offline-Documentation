---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderPassData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState.SetRenderPassData.html"
source_sha256: 3d2e41396fbec3c9e68d2af8f676f0524ac6e0f57743d8846cd83def2b0ef317
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).SetRenderPassData

## Declaration

```csharp
public void SetRenderPassData(int samples,
NativeArray<AttachmentDescriptor> attachments,
NativeArray<SubPassDescriptor> subPasses,
int subPassIndex = 0,
int depthAttachmentIndex = -1,
int shadingRateIndex = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sampleCount | The number of samples per pixel in this rendering configuration. |
| attachments | Array of color attachments used in this rendering configuration. |
| subPasses | Array containing information of each subpass. |
| subPassIndex | Index of the active subpass in this rendering configuration. |
| depthAttachmentIndex | The index of the attachment to be used as the depth/stencil buffer for this rendering configuration. |
| shadingRateIndex | Index of attachment used as shading rate image. |

### Description

Sets the relevant graphics state fields according to the provided render pass data.
