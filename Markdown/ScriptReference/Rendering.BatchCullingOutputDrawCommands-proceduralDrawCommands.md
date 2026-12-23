---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-proceduralDrawCommands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-proceduralDrawCommands.html"
source_sha256: 5abf9a3770f1bc200833befe89c77d08b9d63290d8216d57f39345049327f07f
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).proceduralDrawCommands

## Declaration

```csharp
public BatchDrawCommandProcedural* proceduralDrawCommands;
```

### Description

The array that contains procedural draw commands to render as the result of the OnPerformCulling call.

This can contain as many procedural commands as necessary, and each command can render multiple instances. The culling callback must allocate the memory for this using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.
