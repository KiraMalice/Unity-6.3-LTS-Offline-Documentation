---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.Intersect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.Intersect.html"
source_sha256: f21d7579fa9a5edced9537c76b07dea029822ffddf7fdcb7fa6dbe591199c95b
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).Intersect

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactManifold Intersect(LowLevelPhysics2D.PhysicsShape otherShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| otherShape | The other shape used to check intersection against. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between this shape and another shape.

---

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactManifold Intersect(LowLevelPhysics2D.PhysicsTransform transform,
LowLevelPhysics2D.PhysicsShape otherShape,
LowLevelPhysics2D.PhysicsTransform otherTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where this shape is positioned. |
| otherShape | The other shape used to check intersection against. |
| otherTransform | The transform used to specify where the other shape is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between this shape and another shape.
