---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawRanges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-drawRanges.html"
source_sha256: 581d6563b593674a9b6e4fc9584fc7c2ba4d26e7ba95c8a440ecc551a8f2083e
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).drawRanges

## Declaration

```csharp
public BatchDrawRange* drawRanges;
```

### Description

Contains filtering settings for draw commands, which tell Unity in which conditions it should render a given draw command.

Each draw range covers a continuous range of draw commands in the [BatchCullingOutputDrawCommands.drawCommands](Rendering.BatchCullingOutputDrawCommands-drawCommands.md) array, and the settings in the [BatchDrawRange](Rendering.BatchDrawRange.md) struct apply to all of them. You must populate this with at least one draw range, but you can use more if necessary.  
  
The culling callback must allocate the memory for this command using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.
