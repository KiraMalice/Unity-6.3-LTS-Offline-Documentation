---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-selfCollisionDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-selfCollisionDistance.html"
source_sha256: b18990be97173d8825e2730f4820991e77eb9d1f804599ea0256c6e67a31eb64
---

# [Cloth](Cloth.md).selfCollisionDistance

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float selfCollisionDistance;
```

### Description

Minimum distance at which two cloth particles repel each other (default: 0.0).

A value larger than 0.0 enables particle versus particle collision. Self-collision distance should be smaller than the smallest distance between two particles in the rest configuration. If the distance is larger, self-collision may violate some distance constraints and result in jittering.
