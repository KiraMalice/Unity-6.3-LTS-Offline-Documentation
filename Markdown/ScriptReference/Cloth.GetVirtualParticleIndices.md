---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth.GetVirtualParticleIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth.GetVirtualParticleIndices.html"
source_sha256: 22e60c91f88c4c244523448a147c6fc26216afd8f519e580a34ed5174e0eabbc
---

# [Cloth](Cloth.md).GetVirtualParticleIndices

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public void GetVirtualParticleIndices(List<uint> indicesOutList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indices | List to be populated with virtual particle indices. |

### Description

Get list of indices to be used when generating virtual particles.

Virtual particles provide more robust and accurate collision handling against collision spheres and capsules. More virtual particles will generally increase the accuracy of collision handling, and thus a sufficient number of virtual particles can mimic triangle-based collision handling.
Virtual particles are specified as barycentric interpolation of real particles: The position of a virtual particle is w0 \* P0 + w1 \* P1 + w2 \* P2, where P1, P2, P3 real particle positions. The barycentric weights w0, w1, w2 are stored in a separate table so they can be shared across multiple virtual particles.
