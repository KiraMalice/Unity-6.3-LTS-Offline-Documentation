---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsJoint.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsJoint.DestroyBatch.html"
source_sha256: 1cef3d393c60cac6e3f8543275925f31c3e98a79ffad1a0575c48878debd35db
---

# [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).DestroyBatch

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
