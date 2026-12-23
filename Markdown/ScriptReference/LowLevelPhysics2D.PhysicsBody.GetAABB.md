---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.GetAABB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.GetAABB.html"
source_sha256: 958730b9b3ea3d39a01b3899086ec9566b7a57ce3984d562e7fff9a9987b5207
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).GetAABB

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsAABB GetAABB();
```

### Returns

**PhysicsAABB**
The world AABB that bounds all the shapes attached to this body.

### Description

Get the world AABB that bounds all the shapes attached to this body.
If there are no shapes attached to the body then the returned AABB is empty and centered on the body origin.
