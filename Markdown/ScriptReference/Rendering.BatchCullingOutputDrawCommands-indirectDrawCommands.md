---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-indirectDrawCommands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-indirectDrawCommands.html"
source_sha256: 183d9b88c2b4e1521af89ceccd22439c629d254e828e8850c39f2f5a3f2818a2
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).indirectDrawCommands

## Declaration

```csharp
public BatchDrawCommandIndirect* indirectDrawCommands;
```

### Description

The array that contains indirect draw commands to render as the result of the OnPerformCulling call.

This can contain as many indirect commands as necessary, and each command can render multiple instances. The culling callback must allocate the memory for this using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.
