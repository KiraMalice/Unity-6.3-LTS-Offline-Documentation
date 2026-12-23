---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDistanceJoint.DestroyBatch.html"
source_sha256: 9758493c06c6ab464b532ba132db0841e42182d4e8f307d8fa41216e6a43b2f0
---

# [PhysicsDistanceJoint](LowLevelPhysics2D.PhysicsDistanceJoint.md).DestroyBatch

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
