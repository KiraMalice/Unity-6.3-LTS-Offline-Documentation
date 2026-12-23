---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-preSolveCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-preSolveCallbacks.html"
source_sha256: 0f3ff0f8cfdd0e75a8d870bf5cfa85e466e36446b76fc68037533413de4f8292
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).preSolveCallbacks

## Declaration

```csharp
public bool preSolveCallbacks;
```

### Description

Controls if pre-solve callbacks will be called.
This only applies to Dynamic bodies and is ignored for triggers.
These are relatively expensive so disabling them can provide a significant performance benefit.
A pre-solve callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).
