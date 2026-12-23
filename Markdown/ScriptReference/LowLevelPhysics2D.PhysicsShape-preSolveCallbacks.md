---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-preSolveCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-preSolveCallbacks.html"
source_sha256: 235c9145c5e8d7d268109f810ef6485e7c235c714909f8c2ee965ef24a2a607c
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).preSolveCallbacks

## Declaration

```csharp
public bool preSolveCallbacks;
```

### Description

Controls whether this shape produces pre-solve callbacks.
This only applies to Dynamic bodies and is ignored for triggers.
These are relatively expensive so disabling them can provide a significant performance benefit.
A pre-solve callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).
