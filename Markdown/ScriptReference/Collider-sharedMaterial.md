---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-sharedMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-sharedMaterial.html"
source_sha256: 7fe9b7dc2b2785fe6f517358c6563a82c77ec170f683aacab7cdb1e2e9c8c6d1
---

# [Collider](Collider.md).sharedMaterial

## Declaration

```csharp
public PhysicsMaterial sharedMaterial;
```

### Description

The shared physics material of this collider.

Modifying this material will change the surface properties of all colliders using the material.
In most cases you want to modify [Collider.material](Collider-material.md) instead.
