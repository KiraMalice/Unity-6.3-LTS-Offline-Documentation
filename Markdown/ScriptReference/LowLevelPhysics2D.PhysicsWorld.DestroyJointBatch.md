---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyJointBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyJointBatch.html"
source_sha256: fd21cb43f23ecf85e92fe8ea6ea1a6c7f870471bd57d1155586535c0ecd5c6eb
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DestroyJointBatch

## Declaration

```csharp
public static void DestroyJointBatch(ReadOnlySpan<PhysicsJoint> joints);
```

### Parameters

| Parameter | Description |
| --- | --- |
| joints | The joints to destroy. |

### Description

Destroy a batch of joints.
Any invalid joints will be ignored.
Owned joints will produce a warning and will not be destroyed ([PhysicsJoint.SetOwner](LowLevelPhysics2D.PhysicsJoint.SetOwner.md)).
