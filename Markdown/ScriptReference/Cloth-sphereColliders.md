---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-sphereColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-sphereColliders.html"
source_sha256: 035bab61de363f6b6f0c151336aa9b8338d08dd15e3469aae6e9042850cc75a2
---

# [Cloth](Cloth.md).sphereColliders

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public ClothSphereColliderPair[] sphereColliders;
```

### Description

An array of ClothSphereColliderPairs which this Cloth instance should collide with.

Any ClothSphereColliderPair specified in [Cloth.capsuleColliders](Cloth-capsuleColliders.md) will collide with the cloth vertices. A maximum of 32 spheres are supported.
