---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerCallbacks.OnUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerCallbacks.OnUpdate.html"
source_sha256: 2098a032e8e42ffeeee69cbb9ce4ad064fcb1dbe3349c117190c798350394644
---

# [VFXSpawnerCallbacks](VFX.VFXSpawnerCallbacks.md).OnUpdate

## Declaration

```csharp
public void OnUpdate(VFX.VFXSpawnerState state,
VFX.VFXExpressionValues vfxValues,
VFX.VisualEffect vfxComponent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The spawner state. |
| vfxValues | The values of expression (input properties for a spawner block). |
| vfxComponent | The visual effect. |

### Description

Unity invokes this method when a parent spawner system triggers Update.

Unity invokes Update even if [VFXSpawnerState.playing](VFX.VFXSpawnerState-playing.md) is false.
