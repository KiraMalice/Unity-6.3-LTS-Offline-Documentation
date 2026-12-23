---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-contactRecycleDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-contactRecycleDistance.html"
source_sha256: 3546c76922f1cfde38009f2ecfd07ec2b00122bc7245f524b88677739bb1d536
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).contactRecycleDistance

## Declaration

```csharp
public float contactRecycleDistance;
```

### Description

The contact recycle distance, in meters.
Setting this to zero disables contact point recycling.
Contact recycling reuses contact points across simulation time-steps when the relative movement is small.
This feature improves stability and performance by around 25% (approximately).
Contact points are not recalculated until shapes move more than 5cm (default) relative to each other.
Contact recycling skips some updates such as friction, pre-solve (etc) until the contacts are no longer recycled.
See [PhysicsWorld.contactRecycleDistance](LowLevelPhysics2D.PhysicsWorld-contactRecycleDistance.md).
