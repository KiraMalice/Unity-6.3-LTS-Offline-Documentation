---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode.FixedUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode.FixedUpdate.html"
source_sha256: 0ae4c06ed5ca31db080d9e8716e05943d02631a1c6e3cf0caf28c943dcf29d8c
---

# [SimulationMode](SimulationMode.md).FixedUpdate

## Declaration

```csharp

```

### Description

Use this enumeration to instruct Unity to execute the physics simulation immediately after the [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md).

Executing the physics simulation during [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) provides the most stable physics simulation, however Unity might render multiple frames between simulation updates. This might prevent synchronization of changes made per frame, including contacts between [Collider](Collider.md)s, with the physics simulation. This mode requires [Rigidbody](Rigidbody.md) interpolation to provide smoother movement per frame where appropriate.  
  
Additional resources: [Physics.simulationMode](Physics-simulationMode.md).
