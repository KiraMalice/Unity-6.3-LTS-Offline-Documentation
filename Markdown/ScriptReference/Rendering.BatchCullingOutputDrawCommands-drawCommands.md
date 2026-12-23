---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawCommands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawCommands.html"
source_sha256: 518c0b9ec89295cc04b7f912b4a2e4de9c67507bce6b4080038f3c115ab83d6a
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).drawCommands

## Declaration

```csharp
public BatchDrawCommand* drawCommands;
```

### Description

The array that contains draw commands to render as the result of the OnPerformCulling call.

This can contain as many commands as necessary, and each command can render multiple instances. The culling callback must allocate the memory for this using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.
