---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPair.GetContactPointFaceIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPair.GetContactPointFaceIndex.html"
source_sha256: ed50411a7f0c2af93cada834ac9e270a8acffe2d435d2c0ade8c235c593add32
---

# [ContactPair](ContactPair.md).GetContactPointFaceIndex

## Declaration

```csharp
public uint GetContactPointFaceIndex(int contactIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contactIndex | The [ContactPairPoint](ContactPairPoint.md) index. |

### Returns

**uint**
Index of a face this contact point belongs to.

### Description

Get the index of a face that a particular contact point belongs to in this [ContactPairPoint](ContactPairPoint.md).

Only valid if one of the colliders in this pair is a non-convex MeshCollider. In this case, that collider will always be the second shape of the pair. A value of 0xffffFFFF indicates an error, which could be none of the Colliders were non-convex MeshColliders, or that the contact point index was out of bounds. Use this with [Mesh.triangles](Mesh-triangles.md).
