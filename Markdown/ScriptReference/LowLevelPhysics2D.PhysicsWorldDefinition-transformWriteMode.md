---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-transformWriteMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition-transformWriteMode.html"
source_sha256: fd02a7f81ea2b61c32846774fbd67dc670c9d49e31c1c5d0d1a75ba475006e95
---

# [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition.md).transformWriteMode

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsWorld.TransformWriteMode transformWriteMode;
```

### Description

Controls how transform writing is handled.
Only bodies that have their [PhysicsBody.transformWriteMode](LowLevelPhysics2D.PhysicsBody-transformWriteMode.md) active and produce a [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) will write to a transform.
See [TransformWriteMode](LowLevelPhysics2D.PhysicsWorld.TransformWriteMode.md).
