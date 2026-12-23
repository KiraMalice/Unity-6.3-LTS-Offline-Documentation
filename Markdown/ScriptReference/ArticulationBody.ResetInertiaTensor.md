---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.ResetInertiaTensor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.ResetInertiaTensor.html"
source_sha256: 2e0f3a49d37901241192e96b812d8672ee2c1c77e457a3f0662aca50bdbfdb01
---

# [ArticulationBody](ArticulationBody.md).ResetInertiaTensor

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void ResetInertiaTensor();
```

### Description

Resets the inertia tensor value and rotation.

Computes the inertia tensor and the inertia tensor rotation from the colliders attached to this articulation body and stores it. When you call this method, the inertia tensor value and rotation are automatically updated after any modification of the articulation body.
