---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-proceduralIndirectDrawCommands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-proceduralIndirectDrawCommands.html"
source_sha256: 3acace241e47bbabd5022718b140c6e968c1bd1cf96bb8628fa3198e7c03919e
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).proceduralIndirectDrawCommands

## Declaration

```csharp
public BatchDrawCommandProceduralIndirect* proceduralIndirectDrawCommands;
```

### Description

The array that contains procedural indirect draw commands to render as the result of the OnPerformCulling call.

This can contain as many procedural indirect commands as necessary, and each command can render multiple instances. The culling callback must allocate the memory for this using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.
