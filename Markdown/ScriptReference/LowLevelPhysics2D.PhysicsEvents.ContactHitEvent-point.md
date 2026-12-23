---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-point.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-point.html"
source_sha256: 104fa3fa5890e3ecca6fdd0387bfa1c882099b1b076a6695d684a2aeaca9a3c3
---

# [PhysicsEvents.ContactHitEvent](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent.md).point

## Declaration

```csharp
public Vector2 point;
```

### Description

Point where the shapes hit at the beginning of the time step.
This is a mid-point between the two surfaces.
It could be at speculative point where the two shapes were not touching at the beginning of the time step.
