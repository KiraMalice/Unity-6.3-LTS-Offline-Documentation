---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-automaticInertiaTensor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-automaticInertiaTensor.html"
source_sha256: 50653d7314cbe5a0ad5c22b87256e1008f233935c38302b2dd5d67bc28258308
---

# [Rigidbody](Rigidbody.md).automaticInertiaTensor

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public bool automaticInertiaTensor;
```

### Description

Whether or not to calculate the inertia tensor automatically.

If enabled, the inertia tensor is calculated automatically based on the settings of attached [Collider](Collider.md)s. If no colliders are present, the tensor has a default value of Vector3(1,1,1).
