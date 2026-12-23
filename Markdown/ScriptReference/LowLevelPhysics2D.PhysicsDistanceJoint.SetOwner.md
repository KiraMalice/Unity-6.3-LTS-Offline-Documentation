---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.SetOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.SetOwner.html"
source_sha256: 459321efb52a4b6a22f916975ee6e607ddb796ce82e92a386d58002ad63c0583
---

# [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint.md).SetOwner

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
