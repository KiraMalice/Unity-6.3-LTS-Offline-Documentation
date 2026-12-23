---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-enableContinuousCollision.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-enableContinuousCollision.html"
source_sha256: 07a2ae71960d0b572de9a8808745ebf98a23b4b39999da90da7d96e4f6e35505
---

# [Cloth](Cloth.md).enableContinuousCollision

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public bool enableContinuousCollision;
```

### Description

Enable continuous collision to improve collision stability.

Continuous collision is around 2x more computationally expensive than discrete collision, but it is necessary to detect collision between fast moving objects. Continuous collision analyzes the trajectory of particles and capsules to determine when a contact occurs. After the first time of contact, the particle is moved with the shape until the end of the iteration.
