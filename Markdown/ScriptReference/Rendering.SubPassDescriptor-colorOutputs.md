---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubPassDescriptor-colorOutputs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubPassDescriptor-colorOutputs.html"
source_sha256: 6f813473ac87a3ed9c5227869307b52b27fcb4ca1472e589c80ad18f8cec8401
---

# [SubPassDescriptor](Rendering.SubPassDescriptor.md).colorOutputs

## Declaration

```csharp
public Rendering.AttachmentIndexArray colorOutputs;
```

### Description

Array of attachment indices to be used as the color render targets in this sub pass. These are specificed as indices into the attachment array passed to [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md).
