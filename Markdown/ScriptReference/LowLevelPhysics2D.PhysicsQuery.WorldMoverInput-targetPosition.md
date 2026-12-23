---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-targetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldMoverInput-targetPosition.html"
source_sha256: b981730fb5154be6b0033a60f1d814995f3014b03a16f183dfc73f4832f5903b
---

# [PhysicsQuery.WorldMoverInput](LowLevelPhysics2D.PhysicsQuery.WorldMoverInput.md).targetPosition

## Declaration

```csharp
public Vector2 targetPosition;
```

### Description

The position desired for the mover to achieve.
This is typically calculated using the current velocity, any gravity required and time-integrated by the simulation time-step (delta-time).
