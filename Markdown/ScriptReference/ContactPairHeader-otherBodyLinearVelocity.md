---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader-otherBodyLinearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader-otherBodyLinearVelocity.html"
source_sha256: 547e6aacd9da85f8650499374c3df29df03af65120df1b47ee6f4aa80eeb7d85
---

# [ContactPairHeader](ContactPairHeader.md).otherBodyLinearVelocity

## Declaration

```csharp
public Vector3 otherBodyLinearVelocity;
```

### Description

Linear velocity of the second [Rigidbody](Rigidbody.md) or the [ArticulationBody](ArticulationBody.md) in the pair at the moment of collision.

Returns [Vector3.zero](Vector3-zero.md) if no [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) is attached to the second shape in the pair.
