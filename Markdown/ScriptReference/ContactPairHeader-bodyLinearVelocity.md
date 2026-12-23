---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader-bodyLinearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader-bodyLinearVelocity.html"
source_sha256: 87b3a4a86f7a483557f159a82b35711fabefab06f5421b41edc135d8aee4ee47
---

# [ContactPairHeader](ContactPairHeader.md).bodyLinearVelocity

## Declaration

```csharp
public Vector3 bodyLinearVelocity;
```

### Description

Linear velocity of the first [Rigidbody](Rigidbody.md) or the [ArticulationBody](ArticulationBody.md) in the pair at the moment of collision.

Returns [Vector3.zero](Vector3-zero.md) if no [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md) is attached to the first shape in the pair.
