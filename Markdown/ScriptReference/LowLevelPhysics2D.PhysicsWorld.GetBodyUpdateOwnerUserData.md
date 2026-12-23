---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodyUpdateOwnerUserData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.GetBodyUpdateOwnerUserData.html"
source_sha256: c2618667c7be14f6107b3518d69c3b7aeb707e490f5205c4362c5ef407ab12ed
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).GetBodyUpdateOwnerUserData

## Declaration

```csharp
public NativeArray<PhysicsUserData> GetBodyUpdateOwnerUserData(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsUserData>**
A Native Array containing all [PhysicsBody.ownerUserData](LowLevelPhysics2D.PhysicsBody-ownerUserData.md) for each [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) returned with [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md).

### Description

Get all [PhysicsBody.ownerUserData](LowLevelPhysics2D.PhysicsBody-ownerUserData.md) assigned to each [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) returned with [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md).
The Native Array returned will be of the same length and be ordered the same as the [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) returned with [PhysicsWorld.bodyUpdateEvents](LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.md).
Any [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) that are not valid will return a default [PhysicsUserData](LowLevelPhysics2D.PhysicsUserData.md).
