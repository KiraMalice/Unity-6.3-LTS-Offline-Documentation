---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.GetShapes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.GetShapes.html"
source_sha256: 70a17cf435d1ba6443c1d87bfa230d9ea7a5ee51a91037b339be31d56d44cdf9
---

# [Collider2D](Collider2D.md).GetShapes

## Declaration

```csharp
public int GetShapes(PhysicsShapeGroup2D physicsShapeGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsShapeGroup | The [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) to store the retrieved [PhysicsShape2D](PhysicsShape2D.md) in. |

### Returns

**int**
Returns the number of [PhysicsShape2D](PhysicsShape2D.md) retrieved from the [Collider2D](Collider2D.md).

### Description

Gets all the [PhysicsShape2D](PhysicsShape2D.md) used by the [Collider2D](Collider2D.md).

All [Collider2D](Collider2D.md) represent a high-level definition of 2D geometry that is used to create efficient low-level primitive shapes used by the physics engine for collision detection. These low-level primitive shapes are what the 2D physics gizmos draw within the Unity Editor. This method provides access to a copy of these primitive shapes which can be useful in various use-cases such as debugging and gizmos or rendering [Collider2D](Collider2D.md) geometry at runtime.  
  
Use this method to gain access to a copy of all the low-level primitive shapes that are produced by a [Collider2D](Collider2D.md). If no such shapes exist on the [Collider2D](Collider2D.md) as indicated by [Collider2D.shapeCount](Collider2D-shapeCount.md) then the shape group will not be populated with shapes. If shapes do exist, the group is first emptied before being populated with shapes.  
  
Each [Collider2D](Collider2D.md) produces either a single or multiple [PhysicsShape2D](PhysicsShape2D.md) of a single [PhysicsShapeType2D](PhysicsShapeType2D.md) as indicated below:

- A [CircleCollider2D](CircleCollider2D.md) produces a single [PhysicsShapeType2D.Circle](PhysicsShapeType2D.Circle.md) object
- A [CapsuleCollider2D](CapsuleCollider2D.md) produces a single [PhysicsShapeType2D.Capsule](PhysicsShapeType2D.Capsule.md) object
- An [EdgeCollider2D](EdgeCollider2D.md) produces a single [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md) object
- A [BoxCollider2D](BoxCollider2D.md) produces a single [PhysicsShapeType2D.Polygon](PhysicsShapeType2D.Polygon.md) object (a box is a convex polygon)
- A [PolygonCollider2D](PolygonCollider2D.md) produces either a single or multiple [PhysicsShapeType2D.Polygon](PhysicsShapeType2D.Polygon.md) object(s)
- A [TilemapCollider2D](Tilemaps.TilemapCollider2D.md) produces either a single or multiple [PhysicsShapeType2D.Polygon](PhysicsShapeType2D.Polygon.md) object(s) (each tile can produce multiple polygons so this can produce a lot of data)
- A [CompositeCollider2D](CompositeCollider2D.md) produces either a single or multiple [PhysicsShapeType2D.Polygon](PhysicsShapeType2D.Polygon.md) ([CompositeCollider2D.GeometryType.Polygons](CompositeCollider2D.GeometryType.Polygons.md)) or [PhysicsShapeType2D.Edges](PhysicsShapeType2D.Edges.md) ([CompositeCollider2D.GeometryType.Outlines](CompositeCollider2D.GeometryType.Outlines.md)) object(s)

All [Collider2D](Collider2D.md) shape vertices are stored in the local space of the [Rigidbody2D](Rigidbody2D.md) they are attached to i.e. their vertices are relative to the pose of the [Rigidbody2D](Rigidbody2D.md) therefore when a [Rigidbody2D](Rigidbody2D.md) translates or rotates, the vertices of attached [Collider2D](Collider2D.md) do not change. This is why changes to position or rotation should only ever happen via the [Rigidbody2D](Rigidbody2D.md) as this is the most efficient method. When retrieving shapes, the shape vertices are in the local space of the [Rigidbody2D](Rigidbody2D.md). The current position and rotation of the [Rigidbody2D](Rigidbody2D.md) is stored in [PhysicsShapeGroup2D.localToWorldMatrix](PhysicsShapeGroup2D-localToWorldMatrix.md) and can be used to transform the shape vertices to world space. If the [Collider2D](Collider2D.md) is not attached to any [Rigidbody2D](Rigidbody2D.md) i.e. it is Static then the local space and world space are identical therefore the [PhysicsShapeGroup2D.localToWorldMatrix](PhysicsShapeGroup2D-localToWorldMatrix.md) is set to [Matrix4x4.identity](Matrix4x4-identity.md).  
  
**Note:** It is recommened to reuse the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) because then memory allocations only occur if the number of shapes or vertices retrieved are greater than the existing capacity of the [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). Reusing this object therefore minimizes allocations to a bare minimum and eventually to none so no work is produced for the garbage collector.  
  
Additional resources: [Rigidbody2D.GetShapes](Rigidbody2D.GetShapes.md).

---

## Declaration

```csharp
public int GetShapes(PhysicsShapeGroup2D physicsShapeGroup,
int shapeIndex,
int shapeCount = 1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsShapeGroup | The [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) to store the retrieved [PhysicsShape2D](PhysicsShape2D.md) in. |
| shapeIndex | The index of the first shape to retrieve. This should be in the range of 0 to [Collider2D.shapeCount](Collider2D-shapeCount.md)-1. |
| shapeCount | The number of shapes to retrieve. The `shapeIndex` + `shapeCount` must be less than or equal to [Collider2D.shapeCount](Collider2D-shapeCount.md). |

### Returns

**int**
Returns the number of [PhysicsShape2D](PhysicsShape2D.md) retrieved from the [Collider2D](Collider2D.md). In all cases this should be the same number as `shapeCount` .

### Description

Gets the specified range of the [PhysicsShape2D](PhysicsShape2D.md) used by the [Collider2D](Collider2D.md).
