---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-instanceSortingPositions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-instanceSortingPositions.html"
source_sha256: c9d1e499cea0d114a76547cd6f04ac14dbff35e7e0950ceb2f0e41905b28c526
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).instanceSortingPositions

## Declaration

```csharp
public float* instanceSortingPositions;
```

### Description

If [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) is set for one or more draw commands, the `instanceSortingPositions` array contains explicit `float3` world space positions that Unity uses for depth sorting.  
The culling callback must allocate the memory for the `instanceSortingPositions` using the `UnsafeUtility.Malloc` method and the `Allocator.TempJob` parameter. The memory is released by Unity when the rendering is complete.  
If the length of the array is 0, set its value to null.

The culling callback must allocate the memory for this using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.  
  
If no draw commands contain depth-sorted instances, set this to `null`.
