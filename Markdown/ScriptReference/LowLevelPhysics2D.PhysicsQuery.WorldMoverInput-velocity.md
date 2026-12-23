---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-velocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-velocity.html"
source_sha256: 443244d11959673b59d6e55cb9c1b5c45b1c45e80dc00d776702d085269f3053
---

# [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md).velocity

## Declaration

```csharp
public Vector2 velocity;
```

### Description

The velocity used to calculate the [PhysicsQuery.WorldMoverInput.targetPosition](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-targetPosition.md).
This is not used for movement but it will be returned, modified by any surfaces hit.
This velocity can then be used in subsequent inputs for movement.
