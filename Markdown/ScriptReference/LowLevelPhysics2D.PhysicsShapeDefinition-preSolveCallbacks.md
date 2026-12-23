---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-preSolveCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-preSolveCallbacks.html"
source_sha256: df79ae18cc8bcab1bf9a567eb4843e0ab6aade62cfe8f482e55cfc969e8ff0de
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).preSolveCallbacks

## Declaration

```csharp
public bool preSolveCallbacks;
```

### Description

Controls whether this shape produces pre-solve callbacks.
This only applies to Dynamic bodies and is ignored for triggers.
These are relatively expensive so disabling them can provide a significant performance benefit.
A pre-solve callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).
