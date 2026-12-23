---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerCallbacks.OnPlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerCallbacks.OnPlay.html"
source_sha256: bc84bcee5837c9a29ecf3628feb6e239d3bd28d512782cb0db16680af5fc5a1b
---

# [VFXSpawnerCallbacks](VFX.VFXSpawnerCallbacks.md).OnPlay

## Declaration

```csharp
public void OnPlay(VFX.VFXSpawnerState state,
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

Unity invokes this method when a parent spawner system triggers Play.
