---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsIgnoreJoint.Destroy.html"
source_sha256: 200271ee975d77f3ece23551b9ada8b220f8b93d4579685add46b00b717a4e59
---

# [PhysicsIgnoreJoint](LowLevelPhysics2D.PhysicsIgnoreJoint.md).Destroy

## Declaration

```csharp
public bool Destroy(int ownerKey);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ownerKey | Optional owner key returned when using [PhysicsJoint.SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md). |

### Returns

**bool**
If the joint was destroyed or not.

### Description

Destroy the joint.
If the object is owned with [PhysicsJoint.SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md) then you must provide the owner key it returned. Failing to do so will return a warning and the joint will not be destroyed.
