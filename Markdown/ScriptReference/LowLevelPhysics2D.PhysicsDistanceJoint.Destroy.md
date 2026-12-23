---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.Destroy.html"
source_sha256: 5bda3998dac803c291a11a3195bcb1f3b70393d90ac6530edba7cbfb09ff0528
---

# [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint.md).Destroy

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
