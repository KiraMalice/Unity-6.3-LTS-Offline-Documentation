---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.Destroy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.Destroy.html"
source_sha256: 0d93326cc70b7ca54eca8955080012529c0a56b308be6905ff7de347fd8ca8e3
---

# [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint.md).Destroy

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
