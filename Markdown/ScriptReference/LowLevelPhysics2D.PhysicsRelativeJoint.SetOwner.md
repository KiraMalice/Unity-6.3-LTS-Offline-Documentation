---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.SetOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.SetOwner.html"
source_sha256: a72524cb6376200be67036c91427c7c1a72bf3af96fdf363cd48c26166c16220
---

# [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint.md).SetOwner

## Declaration

```csharp
public int SetOwner(Object owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| owner | The object that owns this joint. This can be NULL if not required. |

### Returns

**int**
An owner key that must be passed to [PhysicsJoint.Destroy](LowLevelPhysics2D.PhysicsJoint.Destroy.md) when destroying the joint.

### Description

Set the (optional) owner object associated with this joint and return an owner key that must be specified when destroying the joint with [PhysicsJoint.Destroy](LowLevelPhysics2D.PhysicsJoint.Destroy.md).
The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects.
You can only set the owner once, multiple attempts will produce a warning.
The lifetime of the specified owner object is not linked to this joint i.e. this joint will still be owned by the owner object, even if it is destroyed.
It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner.
