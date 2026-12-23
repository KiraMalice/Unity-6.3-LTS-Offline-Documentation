---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.GetShapeHash.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.GetShapeHash.html"
source_sha256: 3315f4b881bd17d9f1e628bf3fd62605823fdcdf04de4b4d477208ea0888a148
---

# [Collider2D](Collider2D.md).GetShapeHash

## Declaration

```csharp
public uint GetShapeHash();
```

### Returns

**uint**
A hash value that uniquely identifies the configured geometry of the [Collider2D](Collider2D.md).

### Description

Generates a simple hash value based upon the geometry of the [Collider2D](Collider2D.md).

The geometry of a [Collider2D](Collider2D.md) can be configured by various properties on all of the [Collider2D](Collider2D.md) types such as the radius of a [CircleCollider2D](CircleCollider2D.md) or the size of a [BoxCollider2D](BoxCollider2D.md). The geometry created as opposed to the properties used to generate them are what is is hashed here. Two different [Collider2D](Collider2D.md) that are configured to produce the same geometry produce the same hash.  
  
This hash can be used to determine if the [Collider2D](Collider2D.md) geometry is the same as another [Collider2D](Collider2D.md) geometry or if the geometry has changed by comparing against previous hash values.  
  
A common use-case is when using [Collider2D.CreateMesh](Collider2D.CreateMesh.md) where it is useful to determine if the resulting [Mesh](Mesh.md) would change due to the [Collider2D](Collider2D.md) geometry changing.  
  
Additional resources: [Collider2D.CreateMesh](Collider2D.CreateMesh.md).
