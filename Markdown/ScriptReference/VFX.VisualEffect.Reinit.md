---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.Reinit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.Reinit.html"
source_sha256: 3fb5cfa9536b4f406f4b8283b331a28b332904cb91c0de2f9d50baf8707f0c70
---

# [VisualEffect](VFX.VisualEffect.md).Reinit

## Declaration

```csharp
public void Reinit();
```

### Description

Reintialize visual effect.

- Restores every system to its initial state.  
  
- Resets the internal total time to zero.  
  
- If [VisualEffect.resetSeedOnPlay](VFX.VisualEffect-resetSeedOnPlay.md) is true, this method recomputes a new random seed for the random value generator.  
  
- Invokes [VisualEffect.SendEvent](VFX.VisualEffect.SendEvent.md) with [VisualEffect.initialEventID](VFX.VisualEffect-initialEventID.md).
