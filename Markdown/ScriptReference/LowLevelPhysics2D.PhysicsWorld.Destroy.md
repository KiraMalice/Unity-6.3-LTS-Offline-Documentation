---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.Destroy.html"
source_sha256: 22819b6af6e694a459e5409f757a7742f75e9b4c1c533058212342584726edf0
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).Destroy

## Declaration

```csharp
public bool Destroy(int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ownerKey | Optional owner key returned when using [PhysicsWorld.SetOwner](LowLevelPhysics2D.PhysicsWorld.SetOwner.md). |

### Returns

**bool**
If the world was destroyed or not.

### Description

Destroy a world, destroying all objects contained within it such as all [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) and attached [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) and [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).
If the object is owned with [PhysicsWorld.SetOwner](LowLevelPhysics2D.PhysicsWorld.SetOwner.md) then you must provide the owner key it returned. Failing to do so will return a warning and the world will not be destroyed.
You cannot destroy the [PhysicsWorld.defaultWorld](LowLevelPhysics2D.PhysicsWorld-defaultWorld.md) as it is permanently owned by Unity itself.
