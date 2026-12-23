---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode.Update.html"
source_sha256: 24d13fca1a389195a0fe8ad140e6eadb1f59fcffd657f3efc24220a6525dd89c
---

# [SimulationMode](SimulationMode.md).Update

## Declaration

```csharp

```

### Description

Use this enumeration to instruct Unity to execute the physics simulation immediately after [MonoBehaviour.Update](MonoBehaviour.Update.md).

Executing the physics simulation during [MonoBehaviour.Update](MonoBehaviour.Update.md) provides a less stable and deterministic physics simulation due to the unpredictable fluctuations in framerate that can arise. However, the physics simulation is always synchronized each frame, including contacts between [Collider](Collider.md)s. This mode doesn't require [Rigidbody](Rigidbody.md) interpolation.  
  
Additional resources: [Physics.simulationMode](Physics-simulationMode.md).
