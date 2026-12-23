---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.GetFaceIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.GetFaceIndex.html"
source_sha256: 82fab292c6bd0af5ce4d19ec940d253f5d39c8f37b3453cfe54369e4c1c4bb7b
---

# [ModifiableContactPair](ModifiableContactPair.md).GetFaceIndex

## Declaration

```csharp
public uint GetFaceIndex(int i);
```

### Parameters

| Parameter | Description |
| --- | --- |
| i | Index of the contact point. |

### Returns

**uint**
Index of a face this contact point belongs to.

### Description

Get the index of a face a particular contact point belongs to in this contact pair. Use this with [Mesh.triangles](Mesh-triangles.md).

Only valid if one of the colliders in this pair is a non-convex MeshCollider. In this case, that collider will always be the second shape of the pair.
A value of 0xffffFFFF indicates an error, which could be none of the Colliders were non-convex MeshColliders, or that the contact point index was out of bounds.
