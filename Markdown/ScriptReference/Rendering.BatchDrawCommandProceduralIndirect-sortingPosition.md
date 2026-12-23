---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-sortingPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-sortingPosition.html"
source_sha256: 76d20720f9fb372806826537607e4417bd289db09f5921b2255e28d357458bd4
---

# [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md).sortingPosition

## Declaration

```csharp
public int sortingPosition;
```

### Description

Together with [BatchDrawCommand.flags](Rendering.BatchDrawCommand-flags.md), this specifies how to depth sort the instances in this draw command.

If [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) is set, this contains the index of the first position in the [BatchCullingOutputDrawCommands.instanceSortingPositions](Rendering.BatchCullingOutputDrawCommands-instanceSortingPositions.md) array which contains world-space positions that Unity uses to depth sort the instances. In this case, set this value to the index of the x component of the world space position of the first instance.  
  
 If [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) is not set, Unity casts this value to a float and uses it as an approximate depth to depth sort the instances in the draw command.
