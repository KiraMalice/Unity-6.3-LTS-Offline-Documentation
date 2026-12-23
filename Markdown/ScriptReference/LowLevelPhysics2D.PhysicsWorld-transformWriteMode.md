---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-transformWriteMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-transformWriteMode.html"
source_sha256: 3fa2187bf7dc1bcd11be60b8aa896a45d13ca1aa3903021b90958fda154cd350
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).transformWriteMode

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsWorld.TransformWriteMode transformWriteMode;
```

### Description

Controls how transform writing is handled.
Only bodies that have their [PhysicsBody.transformWriteMode](LowLevelPhysics2D.PhysicsBody-transformWriteMode.md) active and produce a [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) will write to a transform.
See [TransformWriteMode](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.md).
