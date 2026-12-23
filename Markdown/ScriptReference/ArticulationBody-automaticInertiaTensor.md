---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-automaticInertiaTensor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-automaticInertiaTensor.html"
source_sha256: 8cc5a2b60b3aead432ffe9bf4da6a50fa412b035b8fdcbf3f72fddbee101830a
---

# [ArticulationBody](ArticulationBody.md).automaticInertiaTensor

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public bool automaticInertiaTensor;
```

### Description

Whether or not to calculate the inertia tensor automatically.

If enabled, the inertia tensor is calculated automatically based on the settings of attached [Collider](Collider.md)s. If no colliders are present, the tensor has a default value of Vector3(1,1,1).
