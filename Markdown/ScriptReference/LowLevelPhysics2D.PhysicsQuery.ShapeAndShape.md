---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.ShapeAndShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.ShapeAndShape.html"
source_sha256: c5d65d757a059e94d3b6c99cfabe0a465b380d07076c822f8db7e0a26cb51ef8
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).ShapeAndShape

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsShape.ContactManifold ShapeAndShape(LowLevelPhysics2D.PhysicsShape shapeA,
LowLevelPhysics2D.PhysicsTransform transformA,
LowLevelPhysics2D.PhysicsShape shapeB,
LowLevelPhysics2D.PhysicsTransform transformB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeA | The first shape to use. |
| transformA | The transform used to specify where the first geometry is positioned. |
| shapeB | The second shape to use. |
| transformB | The transform used to specify where the second geometry is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between two shapes (UnityEngine.LowLevelPhysics2D.PhysicsShape).
