---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.CreateMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.CreateMesh.html"
source_sha256: 7eecb12c7e3ca09f24d80ec78e924954a66bcefc9756369eefb9f0619af5ed50
---

# [Collider2D](Collider2D.md).CreateMesh

## Declaration

```csharp
public Mesh CreateMesh(bool useBodyPosition,
bool useBodyRotation,
bool useDelaunay = true);
```

### Parameters

| Parameter | Description |
| --- | --- |
| useBodyPosition | Should the mesh be transformed by the position of the attached [Rigidbody2D](Rigidbody2D.md)? |
| useBodyRotation | Should the mesh be transformed by the rotation of the attached [Rigidbody2D](Rigidbody2D.md)? |
| useDelaunay | When true, Delaunay triangulation is used to generate the mesh. This can reduce the number of vertices created in the Collider mesh and reduce the number of small triangle fans produced, both of which can improve overall mesh size and performance. |

### Returns

**Mesh**
The planar [Mesh](Mesh.md) created that matches the collider geometry or NULL if no [Mesh](Mesh.md) could be created.

### Description

Creates a planar [Mesh](Mesh.md) that is identical to the area defined by the [Collider2D](Collider2D.md) geometry.

In simple terms, this method will create a [Mesh](Mesh.md) that exactly represents the area defined by the [Collider2D](Collider2D.md). The created [Mesh](Mesh.md) can then be used for any purpose including but not limited to navigation meshes for 2D navigation. The [Collider2D](Collider2D.md) does not own the created [Mesh](Mesh.md) and you are responsible for its lifetime therefore not deleting the [Mesh](Mesh.md) will result in a memory leak. The [Collider2D](Collider2D.md) is not altered in any way during this call. The [Collider2D](Collider2D.md) must have valid shapes present for a [Mesh](Mesh.md) to be created otherwise NULL will be returned indicating that no [Mesh](Mesh.md) was created.  
  
All [Collider2D](Collider2D.md) geometry lives in the space of the [Rigidbody2D](Rigidbody2D.md) it is attached to. You can select whether the [Mesh](Mesh.md) vertices are transformed by the [Rigidbody2D](Rigidbody2D.md) position and rotation using `useBodyPosition` and `useBodyRotation` respectively. If the [Collider2D](Collider2D.md) is not attached to a [Rigidbody2D](Rigidbody2D.md) then the geometry is permanently in world-space and both `useBodyPosition` and `useBodyRotation` should always be set to false.  
  
What follows is more detail on how the [Collider2D](Collider2D.md) shapes are considered when creating a [Mesh](Mesh.md). Whilst there are many types of [Collider2D](Collider2D.md), they only produce collision geometry which comprise of the following primitive shape types: Circle, Capsule, Polygon and Edge. These primitive types are split into two groups known as closed convex primitives and open primitives. Primitives of type Circle, Capsule and Polygon are closed convex primitives which define a closed convex area bounded by the primitive. The Edge primitive is an open type that defines geometry with no internal area.  
  
A [CircleCollider2D](CircleCollider2D.md) will produce a single circle primitive. A [CapsuleCollider2D](CapsuleCollider2D.md) will produce a single capsule primitive. A [BoxCollider2D](BoxCollider2D.md) will produce a single polygon primitive. A [PolygonCollider2D](PolygonCollider2D.md) can produce multiple polygon primitives to convert a potentially concave area into multiple convex polygons. An [EdgeCollider2D](EdgeCollider2D.md) can produce multiple edge primitives. A [TilemapCollider2D](Tilemaps.TilemapCollider2D.md) can produce multiple polygon primitives (per-tile). A [CompositeCollider2D](CompositeCollider2D.md) can produce either multiple polygon primitives (in Polygon mode) or produce multiple edge primitives (in Outline mode).  
  
When creating a [Mesh](Mesh.md) to represent [Collider2D](Collider2D.md) geometry, all closed convex primitives (circle, capsule and polygon) produce the respective filled area defined by those primitives. In the case where there are multiple polygons, the total area of all the polygons is created. Note that when [BoxCollider2D.edgeRadius](BoxCollider2D-edgeRadius.md) that is greater than zero is used (to produce radial edges), the [Mesh](Mesh.md) is created to also represent that geometry.  
  
When creating a [Mesh](Mesh.md) to represent [Collider2D](Collider2D.md) geometry, all open primitives (edges) have special handling. When the start vertex of the first edge is coincident with the end vertex of the last edge (to define a pseudo-closed area) then a mesh is created to represent that closed area even though 2D physics doesn't itself treat it as such. If the vertex are not coincident then a [Mesh](Mesh.md) will only be created if [EdgeCollider2D.edgeRadius](EdgeCollider2D-edgeRadius.md) is greater than zero as this produces edges with an area.  
  
An [EdgeCollider2D](EdgeCollider2D.md) when used with coincident start/end vertex will create a [Mesh](Mesh.md) that is a convex hull of all edge vertices. Any concave vertex (producing a concave configuration) will be considered as being on the convex hull resulting in a convex planar [Mesh](Mesh.md). If a convex [Mesh](Mesh.md) is required then multiple polygon primitives should be used i.e. a [PolygonCollider2D](PolygonCollider2D.md) or a [CompositeCollider2D](CompositeCollider2D.md) in polygon mode. A [CompositeCollider2D](CompositeCollider2D.md) in outline mode produces edges with coincident start/end vertex so will always create a closed shape [Mesh](Mesh.md) which also supports [CompositeCollider2D.edgeRadius](CompositeCollider2D-edgeRadius.md).  
  
Additional resources: [Collider2D.GetShapeHash](Collider2D.GetShapeHash.md).
