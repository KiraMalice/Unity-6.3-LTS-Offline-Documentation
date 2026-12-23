---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerState-spawnCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerState-spawnCount.html"
source_sha256: f4665dfd5f0cc0888b7b8a43d614211707b8932f5ad37a6596b72ee38d2aa867
---

# [VFXSpawnerState](VFX.VFXSpawnerState.md).spawnCount

## Declaration

```csharp
public float spawnCount;
```

### Description

The current Spawn count.

The Spawn count is relative to a unique frame. If this custom block is the first one in the stack, the Spawn count is 0.0f.  
  
The Spawn system accumulates the Spawn count. Remaining integer values are consumed by a particles system.  
  
For example, the internal constant Spawn rate is implemented this way:

```csharp
state.spawnCount += currentRate * state.deltaTime
```
