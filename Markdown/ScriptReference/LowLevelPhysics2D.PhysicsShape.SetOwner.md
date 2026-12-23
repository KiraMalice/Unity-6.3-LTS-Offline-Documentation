---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SetOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SetOwner.html"
source_sha256: 59a8cc26e4b1c3515871c1c452b6b65328b3e54127db171a1d223fe3cf3f6d13
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).SetOwner

## Declaration

```csharp
public int SetOwner(Object owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| owner | The object that owns this shape. This can be NULL if not required. |

### Returns

**int**
An owner key that must be passed to [PhysicsShape.Destroy](LowLevelPhysics2D.PhysicsShape.Destroy.md) when destroying the shape.

### Description

Set the (optional) owner object associated with this shape and return an owner key that must be specified when destroying the shape with [PhysicsShape.Destroy](LowLevelPhysics2D.PhysicsShape.Destroy.md).
The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects.
You can only set the owner once, multiple attempts will produce a warning.
It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner.
