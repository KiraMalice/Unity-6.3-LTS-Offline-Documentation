---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXSpawnerCallbacks.OnStop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXSpawnerCallbacks.OnStop.html"
source_sha256: d8de1414816c83e75738d99dfa6cf530fb626662d5523d8d1abc7c9121198153
---

# [VFXSpawnerCallbacks](VFX.VFXSpawnerCallbacks.md).OnStop

## Declaration

```csharp
public void OnStop(VFX.VFXSpawnerState state,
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

Unity invokes this method when a parent spawner system triggers Stop.
