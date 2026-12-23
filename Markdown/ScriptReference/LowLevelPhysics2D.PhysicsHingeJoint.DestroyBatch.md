---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsHingeJoint.DestroyBatch.html"
source_sha256: 82bdce0aaeb02c77eb8377f345b9b2dfef2bb1babb4e99a8eb8c7394ebe3eb11
---

# [PhysicsHingeJoint](LowLevelPhysics2D.PhysicsHingeJoint.md).DestroyBatch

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
