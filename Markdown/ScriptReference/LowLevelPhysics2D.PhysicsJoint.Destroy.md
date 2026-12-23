---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsJoint.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsJoint.Destroy.html"
source_sha256: 6929e1de2bc1b3fe0e7c87967671f7c6a9b11e0e9bc6232e76e7236b75a0f3f6
---

# [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).Destroy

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
