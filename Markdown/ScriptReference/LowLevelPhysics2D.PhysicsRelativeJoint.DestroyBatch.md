---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsRelativeJoint.DestroyBatch.html"
source_sha256: e4662a200f9debc5e8398dcbd365e6c2c8c32ef5259a567c0d4673783a424c8c
---

# [PhysicsRelativeJoint](LowLevelPhysics2D.PhysicsRelativeJoint.md).DestroyBatch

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
