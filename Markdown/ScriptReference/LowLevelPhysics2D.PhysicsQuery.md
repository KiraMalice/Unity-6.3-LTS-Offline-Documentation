---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.html"
source_sha256: fdc5f2698f605668ae280e17ea8166bcce267bdf8467ee19f4f9d3247fb579fa
---

# PhysicsQuery

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Various physics queries.

### Static Methods

| Method | Description |
| --- | --- |
| [CapsuleAndCapsule](LowLevelPhysics2D.PhysicsQuery.CapsuleAndCapsule.md) | Check the intersection between Capsule and Capsule geometries. |
| [CapsuleAndCircle](LowLevelPhysics2D.PhysicsQuery.CapsuleAndCircle.md) | Check the intersection between Capsule and Circle geometries. |
| [CastShapes](LowLevelPhysics2D.PhysicsQuery.CastShapes.md) | Cast two shape proxies against each other. Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required. |
| [ChainSegmentAndCapsule](LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCapsule.md) | Check the intersection between ChainSegment and Capsule geometries. |
| [ChainSegmentAndCircle](LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndCircle.md) | Check the intersection between ChainSegment and Circle geometries. |
| [ChainSegmentAndPolygon](LowLevelPhysics2D.PhysicsQuery.ChainSegmentAndPolygon.md) | Check the intersection between ChainSegment and Polygon geometries. |
| [CircleAndCircle](LowLevelPhysics2D.PhysicsQuery.CircleAndCircle.md) | Check the intersection between Circle and Circle geometries. |
| [PolygonAndCapsule](LowLevelPhysics2D.PhysicsQuery.PolygonAndCapsule.md) | Check the intersection between Polygon and Capsule geometries. |
| [PolygonAndCircle](LowLevelPhysics2D.PhysicsQuery.PolygonAndCircle.md) | Check the intersection between Polygon and Circle geometries. |
| [PolygonAndPolygon](LowLevelPhysics2D.PhysicsQuery.PolygonAndPolygon.md) | Check the intersection between Polygon and Polygon geometries. |
| [SegmentAndCapsule](LowLevelPhysics2D.PhysicsQuery.SegmentAndCapsule.md) | Check the intersection between Segment and Capsule geometries. |
| [SegmentAndCircle](LowLevelPhysics2D.PhysicsQuery.SegmentAndCircle.md) | Check the intersection between Segment and Circle geometries. |
| [SegmentAndPolygon](LowLevelPhysics2D.PhysicsQuery.SegmentAndPolygon.md) | Check the intersection between Segment and Polygon geometries. |
| [SegmentDistance](LowLevelPhysics2D.PhysicsQuery.SegmentDistance.md) | Calculate the distance and closest points between two segments. |
| [ShapeAndShape](LowLevelPhysics2D.PhysicsQuery.ShapeAndShape.md) | Check the intersection between two shapes (UnityEngine.LowLevelPhysics2D.PhysicsShape). |
| [ShapeDistance](LowLevelPhysics2D.PhysicsQuery.ShapeDistance.md) | Calculate the distance and closest points between two shape proxies. |
| [ShapeTimeOfImpact](LowLevelPhysics2D.PhysicsQuery.ShapeTimeOfImpact.md) | Calculate the upper bound on time before two shape proxies penetrate i.e. the time-of-impact. Time is represented as a fraction in the range [0, maxInterval]. This uses a swept separating axis and may miss some intermediate, non-tunneling collisions. |
