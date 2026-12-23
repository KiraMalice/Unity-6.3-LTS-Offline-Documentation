---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader-bodyAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader-bodyAngularVelocity.html"
source_sha256: f0b23559cfa16c4e6f93c6ab5f988aaee94e75fb20f8b763b48f8c7581cb6e37
---

# [ContactPairHeader](ContactPairHeader.md).bodyAngularVelocity

## Declaration

```csharp
public Vector3 bodyAngularVelocity;
```

### Description

Angular velocity of the first [Rigidbody](Rigidbody.md) or the [ArticulationBody](ArticulationBody.md) in the pair at the moment of collision.

Returns [Vector3.zero](Vector3-zero.md) if no [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) is attached to the first shape in the pair.
