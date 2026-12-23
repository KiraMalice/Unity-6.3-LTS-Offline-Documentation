---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProcedural-visibleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProcedural-visibleCount.html"
source_sha256: 96fd06eba939dc0841f0e8ef0c220693b6bd3f64078590698e98ccff78737c24
---

# [BatchDrawCommandProcedural](Rendering.BatchDrawCommandProcedural.md).visibleCount

## Declaration

```csharp
public uint visibleCount;
```

### Description

The number of instances to draw with this draw command. This must be a value greater than `1`.

If [BatchDrawCommandFlags.HasSortingPosition](Rendering.BatchDrawCommandFlags.HasSortingPosition.md) is set, you must set this to `1`. This is because Unity doesn't sort instances within a draw command, it only sorts draw commands. This means that you must place depth-sorted instances in separate draw commands.
