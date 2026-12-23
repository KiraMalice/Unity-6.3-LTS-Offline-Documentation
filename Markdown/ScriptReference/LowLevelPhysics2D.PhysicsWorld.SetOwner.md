---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.SetOwner.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.SetOwner.html"
source_sha256: 65ccd4a6a80e9b957cef61b055ccff7b1ddf1fcb3f54f21eb08cd76407a07b9f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).SetOwner

## Declaration

```csharp
public int SetOwner(Object owner);
```

### Parameters

| Parameter | Description |
| --- | --- |
| owner | The object that owns this world. This can be NULL if not required. |

### Returns

**int**
An owner key that must be passed to [PhysicsWorld.Destroy](LowLevelPhysics2D.PhysicsWorld.Destroy.md) when destroying the body.

### Description

Set the (optional) owner object associated with this world and return an owner key that must be specified when destroying the world with [PhysicsWorld.Destroy](LowLevelPhysics2D.PhysicsWorld.Destroy.md).
The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects.
You can only set the owner once, multiple attempts will produce a warning.
The lifetime of the specified owner object is not linked to this world i.e. this world will still be owned by the owner object, even if it is destroyed.
It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner.
