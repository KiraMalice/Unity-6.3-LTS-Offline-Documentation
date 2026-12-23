---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics.GeometryHolder.As.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics.GeometryHolder.As.html"
source_sha256: 738ef474b70e6ec65dea47b32f90778ab9fdf384dd93afd2d0af85d3b3435757
---

# [GeometryHolder](LowLevelPhysics.GeometryHolder.md).As

## Declaration

```csharp
public T As();
```

### Returns

**T**
Returns the basic geometric shape which is stored in the GeometryHolder.

### Description

Return the specified geometric shape stored inside this Geometry Holder object.

This function throws an InvalidOperationException if you try to request a geometric shape that is not stored in the GeometryHolder.  
  
In the case of [CapsuleGeometry](LowLevelPhysics.CapsuleGeometry.md), when Unity retrieves the shape from a [CapsuleCollider](CapsuleCollider.md) component, the [CapsuleCollider.direction](CapsuleCollider-direction.md) is not included. For this reason, you should assume the direction is always along the X axis.  
  
Additional resources: [BoxGeometry](LowLevelPhysics.BoxGeometry.md), [SphereGeometry](LowLevelPhysics.SphereGeometry.md), [CapsuleGeometry](LowLevelPhysics.CapsuleGeometry.md), [ConvexMeshGeometry](LowLevelPhysics.ConvexMeshGeometry.md), [TriangleMeshGeometry](LowLevelPhysics.TriangleMeshGeometry.md), [TerrainGeometry](LowLevelPhysics.TerrainGeometry.md).
