---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-visibleInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-visibleInstances.html"
source_sha256: 39eab81a301e7df6d2e37e1142ac7da110ef0c4a00d5259b474e3aa55dbbc9d0
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).visibleInstances

## Declaration

```csharp
public int* visibleInstances;
```

### Description

The indices of visible instances to render.

Because each draw command can have a different number of instances, BatchRendererGroup stores the instance indices here, and each draw command indexes them with the visibleOffset property. The instance indices are zero-based indices that Unity passes directly to the shader which should use the value to determine where to load instance data from.  
  
The culling callback must allocate the memory for this command using [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md) with the [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) parameter. Unity releases this memory when it finishes rendering the draw commands.  
  
The visible instance indices only use the least significant 24 bits for the actual instance index and use the highest 8 bits for the LOD crossfade factor. In a future version of BatchRendererGroup, this restriction will only apply to draw commands which actually set the LODCrossFade flag. This will enable you to use all 32 bits which is useful if you want to encode data directly into the index.
