---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.SetVirtualParticleWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.SetVirtualParticleWeights.html"
source_sha256: eefd5c1e5446450e7146d15123d034aba81b2e6a3d69fecc875aae68dbe65a6a
---

# [Cloth](Cloth.md).SetVirtualParticleWeights

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public void SetVirtualParticleWeights(List<Vector3> weights);
```

### Parameters

| Parameter | Description |
| --- | --- |
| weights | List of weights to be used when setting virutal particles for cloth. |

### Description

Sets weights to be used when generating virtual particles for cloth.

Virtual particles provide more robust and accurate collision handling against collision spheres and capsules. More virtual particles will generally increase the accuracy of collision handling, and thus a sufficient number of virtual particles can mimic triangle-based collision handling.
Virtual particles are specified as barycentric interpolation of real particles: The position of a virtual particle is w0 \* P0 + w1 \* P1 + w2 \* P2, where P1, P2, P3 real particle positions. The barycentric weights w0, w1, w2 are stored in a separate table so they can be shared across multiple virtual particles.
