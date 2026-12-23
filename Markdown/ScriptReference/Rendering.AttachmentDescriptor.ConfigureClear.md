---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentDescriptor.ConfigureClear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentDescriptor.ConfigureClear.html"
source_sha256: 9bb2fd9e57ec27130ecefbd83b5df93adc2d94383a5bcd4889ce5c5e83051486
---

# [AttachmentDescriptor](Rendering.AttachmentDescriptor.md).ConfigureClear

## Declaration

```csharp
public void ConfigureClear(Color clearColor,
float clearDepth,
uint clearStencil);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clearCol | Color clear value. Ignored on depth/stencil attachments. |
| clearDep | Depth clear value. Ignored on color surfaces. |
| clearStenc | Stencil clear value. Ignored on color or depth-only surfaces. |

### Description

When the RenderPass starts, clear this attachment into the color or depth/stencil values given (depending on the format of this attachment). Changes [loadAction](Rendering.AttachmentDescriptor-loadAction.md) to [RenderBufferLoadAction.Clear](Rendering.RenderBufferLoadAction.Clear.md).
