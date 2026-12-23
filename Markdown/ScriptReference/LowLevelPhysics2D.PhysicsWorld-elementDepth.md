---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-elementDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-elementDepth.html"
source_sha256: f3f8416cb73260620b52d54f093a7cb793fa975d8082344d90febf8ed072bba8
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).elementDepth

## Declaration

```csharp
public float elementDepth;
```

### Description

Controls the element depth.
When using custom drawing of geometry or primitive shapes there is no reference to the orthogonal axis used with
respect to the current [PhysicsWorld.transformPlane](LowLevelPhysics2D.PhysicsWorld-transformPlane.md).  
  
 The element depth is in world-space and for each transform plan is defined as:

- Element depth is rendered along the Z axis when using [PhysicsWorld.TransformPlane.XY](LowLevelPhysics2D.PhysicsWorld.TransformPlane.XY.md).
- Element depth is rendered along the Y axis when using [PhysicsWorld.TransformPlane.XZ](LowLevelPhysics2D.PhysicsWorld.TransformPlane.XZ.md).
- Element depth is rendered along the X axis when using [PhysicsWorld.TransformPlane.ZY](LowLevelPhysics2D.PhysicsWorld.TransformPlane.ZY.md).

You should set the element depth before performing any custom draw.  
  
 The element depth will be reset to zero when rendering is complete.
This is only used in the Unity Editor or in a Development Player.
