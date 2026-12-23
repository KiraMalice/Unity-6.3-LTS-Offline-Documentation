---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.SegmentGeometry.Intersect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.SegmentGeometry.Intersect.html"
source_sha256: c3f376b9da782e99a30d55b31189721eaf4f12c48abedd91f8013a60f8bb782f
---

# [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).Intersect

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactManifold Intersect(LowLevelPhysics2D.PhysicsTransform transform,
LowLevelPhysics2D.CircleGeometry otherGeometry,
LowLevelPhysics2D.PhysicsTransform otherTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where this geometry is positioned. |
| otherGeometry | The other geometry used to check intersection against. |
| otherTransform | The transform used to specify where the other geometry is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between this geometry and another.

---

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactManifold Intersect(LowLevelPhysics2D.PhysicsTransform transform,
LowLevelPhysics2D.CapsuleGeometry otherGeometry,
LowLevelPhysics2D.PhysicsTransform otherTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where this geometry is positioned. |
| otherGeometry | The other geometry used to check intersection against. |
| otherTransform | The transform used to specify where the other geometry is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between this geometry and another.

---

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactManifold Intersect(LowLevelPhysics2D.PhysicsTransform transform,
LowLevelPhysics2D.PolygonGeometry otherGeometry,
LowLevelPhysics2D.PhysicsTransform otherTransform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where this geometry is positioned. |
| otherGeometry | The other geometry used to check intersection against. |
| otherTransform | The transform used to specify where the other geometry is positioned. |

### Returns

**ContactManifold**
The contact manifold fully detailing the intersection.

### Description

Check the intersection between this geometry and another.
