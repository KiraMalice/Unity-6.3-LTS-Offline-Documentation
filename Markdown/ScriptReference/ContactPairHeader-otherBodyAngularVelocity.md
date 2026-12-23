---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader-otherBodyAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader-otherBodyAngularVelocity.html"
source_sha256: 5bdbf466f37c440192843ef49cfbf6e261497580e8769475a510eb53f6f852c7
---

# [ContactPairHeader](ContactPairHeader.md).otherBodyAngularVelocity

## Declaration

```csharp
public Vector3 otherBodyAngularVelocity;
```

### Description

Angular velocity of the second [Rigidbody](Rigidbody.md) or the [ArticulationBody](ArticulationBody.md) in the pair at the moment of collision.

Returns [Vector3.zero](Vector3-zero.md) if no [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) is attached to the second shape in the pair.
