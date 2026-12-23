---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SimulationMode2D.FixedUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SimulationMode2D.FixedUpdate.html"
source_sha256: b6a394aaae547a9045777cffe43ef8a19d7337fe8e97e2f3d7afd8f1b0aea2d3
---

# [SimulationMode2D](SimulationMode2D.md).FixedUpdate

## Declaration

```csharp

```

### Description

Use this enumeration to specify to Unity that it should execute the physics simulation immediately after the [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md).

Executing the physics simulation during [MonoBehaviour.FixedUpdate](MonoBehaviour.FixedUpdate.md) provides the most stable physics simulation however, Unity may render multiple frames between simulation updates. This means that changes made per-frame may not be synchronized with the physics simulation including contacts between [Collider2D](Collider2D.md). In this mode [Rigidbody2D](Rigidbody2D.md) interpolation should be used to provide smoother movement per-frame where appropriate.  
  
Additional resources: [Physics2D.simulationMode](Physics2D-simulationMode.md).
