---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetSpawnSystemInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetSpawnSystemInfo.html"
source_sha256: 5b8086a722f9c0c24fa4bc0c39259108de65065e9eded9c8e4283154b22a36e2
---

# [VisualEffect](VFX.VisualEffect.md).GetSpawnSystemInfo

## Declaration

```csharp
public VFX.VFXSpawnerState GetSpawnSystemInfo(string name);
```

## Declaration

```csharp
public void GetSpawnSystemInfo(int nameID,
VFX.VFXSpawnerState spawnState);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The system ID. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| spawnState | A modified [VFXSpawnerState](VFX.VFXSpawnerState.md) instance. |

### Description

Gets state on a spawn system.

Use [VFXSpawnerState](VFX.VFXSpawnerState.md) as parameter to avoid an allocation.
