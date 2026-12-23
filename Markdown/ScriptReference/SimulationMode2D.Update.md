---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode2D.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode2D.Update.html"
source_sha256: 4730bb7641109e0f2c80321bbccee79aeb22ab74b85437984d58ec2fcdbb9ae5
---

# [SimulationMode2D](SimulationMode2D.md).Update

## Declaration

```csharp

```

### Description

Use this enumeration to specify to Unity that it should execute the physics simulation immediately after [MonoBehaviour.Update](MonoBehaviour.Update.md).

Executing the physics simulation during [MonoBehaviour.Update](MonoBehaviour.Update.md) provides a less stable and deterministic physics simulation due to the unpredictable fluctuations in framerate that can arise. However, the physics simulation is always synchronized each frame, including contacts between [Collider2D](Collider2D.md). Using this mode, [Rigidbody2D](Rigidbody2D.md) interpolation is not required as the simulation is updated per-frame.  
  
Additional resources: [Physics2D.simulationMode](Physics2D-simulationMode.md).
