---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerState-loopCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerState-loopCount.html"
source_sha256: a38df8aacfe372a89fdcd169e07da4cde6b1f8110a2034862cbd8b5a06083b6c
---

# [VFXSpawnerState](VFX.VFXSpawnerState.md).loopCount

## Declaration

```csharp
public int loopCount;
```

### Description

The current loop count.

A VFXSpawner considers a negative value as an infinite count. The VFXSpawner resets this value whenever you invoke Play on the Spawn context.
