---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWheelJoint.DestroyBatch.html"
source_sha256: 7bcd12fb8d1b326a2faac0b29d3918b9c4c16fa78fae8a38814c1db3a41e8b24
---

# [PhysicsWheelJoint](LowLevelPhysics2D.PhysicsWheelJoint.md).DestroyBatch

## Declaration

```csharp
public static void DestroyBatch(ReadOnlySpan<PhysicsJoint> joints);
```

### Parameters

| Parameter | Description |
| --- | --- |
| joints | The joints to destroy. |

### Description

Destroy a batch of joints.
Owned joints will produce a warning and will not be destroyed (see [PhysicsJoint.SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md)).
Any invalid joints will be ignored.
