---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-transformTweening.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-transformTweening.html"
source_sha256: f54cc6e0654e9a70056aec411f985e56c1dcdd1ce12e4e0fa85623d089dbdab0
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).transformTweening

## Declaration

```csharp
public bool transformTweening;
```

### Description

Controls if Transform tweening is used. Transform tweening is where bodies that have their [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) set, write to the UnityEngine.Transform each frame
depending on the specific body [TransformWriteMode](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.md) set.
Regardless of this setting, Transform tweening is never used if the [PhysicsWorld.simulationType](LowLevelPhysics2D.PhysicsWorld-simulationType.md) is [PhysicsWorld.SimulationType.Update](LowLevelPhysics2D.PhysicsWorld.SimulationType.Update.md) or [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md) is [PhysicsWorld.TransformWriteMode.Off](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Off.md).
