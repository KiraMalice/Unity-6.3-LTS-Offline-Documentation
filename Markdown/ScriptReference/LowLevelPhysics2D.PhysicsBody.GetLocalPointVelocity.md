---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.GetLocalPointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.GetLocalPointVelocity.html"
source_sha256: 6af2603f54c247e80d4c0b1ce2b9335a0c26e419d2c828c63595d389ed72247c
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).GetLocalPointVelocity

## Declaration

```csharp
public Vector2 GetLocalPointVelocity(Vector2 localPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPoint | The local point to transform. |

### Returns

**Vector2**
The linear velocity at the specified local point attached to a body.

### Description

Get the linear velocity of a local point attached to a body. Usually in meters per second.
