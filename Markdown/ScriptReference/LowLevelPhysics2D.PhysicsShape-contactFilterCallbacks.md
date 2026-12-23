---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-contactFilterCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-contactFilterCallbacks.html"
source_sha256: f93ada0feb717899788c309c2a34328a8445f8f8934357299f14f68f7a29d72c
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).contactFilterCallbacks

## Declaration

```csharp
public bool contactFilterCallbacks;
```

### Description

Controls whether this shape produces contact filter callbacks.
A contact filter callback allows direct control over whether a contact will be created between a pair of shapes.
This applies to both triggers and non-triggers but only with to Dynamic bodies
These are relatively expensive so disabling them can provide a significant performance benefit.
A contact filter callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IContactFilterCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.md).
