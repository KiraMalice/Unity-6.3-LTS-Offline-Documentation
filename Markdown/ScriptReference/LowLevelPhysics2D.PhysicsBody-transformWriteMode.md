---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody-transformWriteMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody-transformWriteMode.html"
source_sha256: 68a235b0585d1aa29fca1afaa5e4f5163a5cfcf21ba93aa70831dd4dd20249b0
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).transformWriteMode

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsBody.TransformWriteMode transformWriteMode;
```

### Description

Get/Set how the [PhysicsBody.transformObject](LowLevelPhysics2D.PhysicsBody-transformObject.md) should be written to after the simulation has completed.
Transform write will only occur if it is enabled on the world using [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md).
