---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.NextSubPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.NextSubPass.html"
source_sha256: 891e59e7f032df69159690a71300b1ca2578bd6cd76c2661cb30fde0a8fa8477
---

# [CommandBuffer](Rendering.CommandBuffer.md).NextSubPass

## Declaration

```csharp
public void NextSubPass();
```

### Description

Start the next native subpass as discribed by [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md).

This can only be called during an active native render pass (encapsulated by [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md) and [CommandBuffer.EndRenderPass](Rendering.CommandBuffer.EndRenderPass.md)). You need to call this function for every subpass listed in [CommandBuffer.BeginRenderPass](Rendering.CommandBuffer.BeginRenderPass.md) expect for the first subpass (implicitly called by BeginRenderPass).
