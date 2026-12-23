---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactRecycleDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactRecycleDistance.html"
source_sha256: 1f877ce38daad481d602f71720ba5ab32d4f70c769f793eebaad45d36f645907
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).contactRecycleDistance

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
