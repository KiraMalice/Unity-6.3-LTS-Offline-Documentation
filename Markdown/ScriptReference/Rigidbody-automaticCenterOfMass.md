---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-automaticCenterOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-automaticCenterOfMass.html"
source_sha256: 80c3afa7e8ad0bca8eae57f52430e3fc1e2442bc09aeca3155f1553b8529c651
---

# [Rigidbody](Rigidbody.md).automaticCenterOfMass

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public bool automaticCenterOfMass;
```

### Description

Whether or not to calculate the center of mass automatically.

If enabled, the center of mass is calculated automatically based on the settings of attached [Collider](Collider.md)s. If no colliders are present, the center of mass has a default value of Vector3(0,0,0).
