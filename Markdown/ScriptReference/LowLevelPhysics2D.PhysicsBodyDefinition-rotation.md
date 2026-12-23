---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-rotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-rotation.html"
source_sha256: 3068eda6566fb95103dce3cba6169962268077f55ce51e1379f13c5635cfa0ea
---

# [PhysicsBodyDefinition](LowLevelPhysics2D.PhysicsBodyDefinition.md).rotation

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsRotate rotation;
```

### Description

The initial rotation of the body, in world-space.
Bodies should be created with the desired rotation as creating bodies at the origin and then rotating them nearly doubles the cost of body creation, especially if the body is moved after shapes have been added.
