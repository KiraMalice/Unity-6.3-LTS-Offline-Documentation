---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingOutputDrawCommands-instanceSortingPositionFloatCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingOutputDrawCommands-instanceSortingPositionFloatCount.html"
source_sha256: c9d6d0444f88e20b751fb192edeec0f2bf45ef47c4f03ade029f9080fc4f66a5
---

# [BatchCullingOutputDrawCommands](Rendering.BatchCullingOutputDrawCommands.md).instanceSortingPositionFloatCount

## Declaration

```csharp
public int instanceSortingPositionFloatCount;
```

### Description

If [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) is set for one or more draw commands, this contains float3 world-space positions that Unity uses for depth sorting.

You must set this in the [OnPerformCulling](Rendering.BatchRendererGroup.OnPerformCulling.md) callback.  
  
**Note**: The number of elements is expressed in floats. Because Unity expects three floats per instance, you should set this value to three times the number of depth-sorted instances.
