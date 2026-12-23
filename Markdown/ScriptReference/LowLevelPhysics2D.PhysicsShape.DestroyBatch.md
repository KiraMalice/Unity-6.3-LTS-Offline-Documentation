---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.DestroyBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.DestroyBatch.html"
source_sha256: a021a02ea6e0009c5f6b84afd4a7e92eb5d62401ff64bccb1914ea22ffc89117
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).DestroyBatch

## Declaration

```csharp
public static void DestroyBatch(ReadOnlySpan<PhysicsShape> shapes,
bool updateBodyMass);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapes | The shapes to destroy. |
| updateBodyMass | Whether to update the body mass configuration. Not doing so is faster, especially when destroying multiple shapes. |

### Description

Destroy a batch of shapes, destroying all [Contact](LowLevelPhysics2D.PhysicsShape.Contact.md) the shapes are involved in.
Any invalid shapes will be ignored including chain segment shapes created via a [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) (the chain must be destroyed)."
Owned shapes will produce a warning and will not be destroyed (See [PhysicsShape.SetOwner](LowLevelPhysics2D.PhysicsShape.SetOwner.md)).
See [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md).
