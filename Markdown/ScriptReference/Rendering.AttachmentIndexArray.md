---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentIndexArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentIndexArray.html"
source_sha256: 8768452db525bb588a07a0899b9ceb2b441b5c0fee16e60d56f589e3b9ea4562
---

# AttachmentIndexArray

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Struct encapsulating a fixed list of attachment indices used when declaring native render passes.

This fixed size struct allows for non-GC declaration of the required indices.
Indices point into the attachment list as pass to [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md)  
  
Additional resources: [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Emtpy](Rendering.AttachmentIndexArray.Emtpy.md) | Utility to declare an empty index array. |
| [MaxAttachments](Rendering.AttachmentIndexArray.MaxAttachments.md) | Maximum number of indices this struct can hold. This is directly tied to the maximum number of attachments in a native render pass (8). |

### Properties

| Property | Description |
| --- | --- |
| [Length](Rendering.AttachmentIndexArray.Length.md) | Number of elements in the AttachmentIndexArrayp. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AttachmentIndexArray](Rendering.AttachmentIndexArray-ctor.md) | Create and initialize a new AttachmentIndexArray. |
