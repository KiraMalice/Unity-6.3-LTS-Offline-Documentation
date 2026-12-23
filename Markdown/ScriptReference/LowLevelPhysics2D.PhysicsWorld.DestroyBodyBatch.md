---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyBodyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyBodyBatch.html"
source_sha256: 15ff2570cf40a05cfea4da153dab5792f98ac6d9cdbeccf8b14dd684489e460c
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DestroyBodyBatch

## Declaration

```csharp
public static void DestroyBodyBatch(ReadOnlySpan<PhysicsBody> bodies);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bodies | The bodies to destroy. |

### Description

Destroy a batch of bodies.
Any invalid bodies will be ignored.
Owned bodies will produce a warning and will not be destroyed (See [PhysicsBody.SetOwner](LowLevelPhysics2D.PhysicsBody.SetOwner.md)).
