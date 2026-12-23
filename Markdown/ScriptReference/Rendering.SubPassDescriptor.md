---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SubPassDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SubPassDescriptor.html"
source_sha256: a892d8c7fef9bf57719ce01ff6eac6ef0f15437f13953b0aec88b8354bddea99
---

# SubPassDescriptor

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Structure discribing a single native subpass.

### Properties

| Property | Description |
| --- | --- |
| [colorOutputs](Rendering.SubPassDescriptor-colorOutputs.md) | Array of attachment indices to be used as the color render targets in this sub pass. These are specificed as indices into the attachment array passed to CommandBuffer.BeginRenderPass. |
| [flags](Rendering.SubPassDescriptor-flags.md) | Flags controlling specific reading behaviour of depth and stencil attachments. |
| [inputs](Rendering.SubPassDescriptor-inputs.md) | Array of attachment indices to be used as input attachments in this sub pass. These are specificed as indices into the attachment array passed to CommandBuffer.BeginRenderPass. |
