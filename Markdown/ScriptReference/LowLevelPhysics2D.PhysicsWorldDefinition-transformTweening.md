---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-transformTweening.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-transformTweening.html"
source_sha256: 29d4b8f5e9ecd0538bf38be76248f83d2dc46bd7efc5eeb89f88881dbc76c912
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).transformTweening

## Declaration

```csharp
public bool transformTweening;
```

### Description

Controls if Transform tweening is used. Transform tweening is where bodies that have their [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) set, write to the UnityEngine.Transform each frame
depending on the specific body [TransformWriteMode](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.md) set.
Regardless of this setting, Transform tweening is never used if the [PhysicsWorld.simulationType](LowLevelPhysics2D.PhysicsWorld-simulationType.md) set to [PhysicsWorld.SimulationType.Update](LowLevelPhysics2D.PhysicsWorld.SimulationType.Update.md) or [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md) is [PhysicsWorld.TransformWriteMode.Off](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.Off.md).
See [PhysicsWorld.transformTweening](LowLevelPhysics2D.PhysicsWorld-transformTweening.md).
