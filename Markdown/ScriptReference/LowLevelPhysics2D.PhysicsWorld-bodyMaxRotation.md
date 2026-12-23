---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-bodyMaxRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-bodyMaxRotation.html"
source_sha256: 30a996eb4d4d8644dbdf4a05e87593832afbc80339906de7f7b0f836498ae5cb
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).bodyMaxRotation

## Declaration

```csharp
public static float bodyMaxRotation;
```

### Description

The maximum rotation of a body per time step, in degrees. This limit is very large and is used to prevent numerical problems.
This value is approximately 45-degrees or 0.25f \* [PhysicsMath.PI](LowLevelPhysics2D.PhysicsMath.PI.md) radians.
