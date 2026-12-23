---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-preSolveCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-preSolveCallbacks.html"
source_sha256: e4f7efbe7feeeef2bbc74ab9cb4583231b7045950bbe4a92f5d89de6cecc5e33
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).preSolveCallbacks

## Declaration

```csharp
public bool preSolveCallbacks;
```

### Description

Controls if pre-solve callbacks will be called.
This only applies to Dynamic bodies and is ignored for triggers.
These are relatively expensive so disabling them can provide a significant performance benefit.
A pre-solve callback will call the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved if they implement [IPreSolveCallback](LowLevelPhysics2D.PhysicsCallbacks.IPreSolveCallback.md).
