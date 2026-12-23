---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-capsuleColliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-capsuleColliders.html"
source_sha256: c3c1a3bb5db2c87602e67e09176fc048cb9b1bd7b723ff7b332a85127dc29e76
---

# [Cloth](Cloth.md).capsuleColliders

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public CapsuleCollider[] capsuleColliders;
```

### Description

An array of CapsuleColliders which this Cloth instance should collide with.

Any capsule colliders specified in [Cloth.capsuleColliders](Cloth-capsuleColliders.md) will collide with the cloth vertices. A maximum of 32 capsules are supported.
