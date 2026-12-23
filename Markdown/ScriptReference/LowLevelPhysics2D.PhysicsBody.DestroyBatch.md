---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.DestroyBatch.html"
source_sha256: 9bda7a5a9be1d9093054da232f254d4706ca359845d47618104f203dc159fbaf
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).DestroyBatch

## Declaration

```csharp
public static void DestroyBatch(ReadOnlySpan<PhysicsBody> bodies);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bodies | The bodies to destroy. |

### Description

Destroy a batch of bodies, destroying all attached [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) and [PhysicsJoint](LowLevelPhysics2D.PhysicsJoint.md).
Any invalid bodies will be ignored.
Owned bodies will produce a warning and will not be destroyed (See [PhysicsBody.SetOwner](LowLevelPhysics2D.PhysicsBody.SetOwner.md)).
