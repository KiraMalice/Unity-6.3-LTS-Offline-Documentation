---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-contactFilterCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-contactFilterCallbacks.html"
source_sha256: d6fb77aa23cd8ce95491b6ba1d0deb78d02cdf6887b7eeaa7876ecdc4d83338e
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).contactFilterCallbacks

## Declaration

```csharp
public bool contactFilterCallbacks;
```

### Description

Controls if contact filter callbacks will be called.
A contact filter callback allows direct control over whether a contact will be created between a pair of shapes.
This applies to both triggers and non-triggers but only with Dynamic bodies.
These are relatively expensive so disabling them can provide a significant performance benefit.
A contact filter callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IContactFilterCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactFilterCallback.md).
