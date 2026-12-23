---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-contactOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-contactOffset.html"
source_sha256: e6c3d7a427f6d0c083e56fa04b9116388f1f7c2a1dd1760b9eabb8d4339546ed
---

# [Collider](Collider.md).contactOffset

## Declaration

```csharp
public float contactOffset;
```

### Description

Contact offset value of this collider.

Colliders whose distance is less than the sum of their contactOffset values will generate contacts. The contact offset must be positive. Contact offset allows the collision detection system to predictively enforce the contact constraint even when the objects are slightly separated.
