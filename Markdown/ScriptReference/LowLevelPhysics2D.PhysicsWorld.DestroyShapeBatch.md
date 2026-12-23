---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyShapeBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DestroyShapeBatch.html"
source_sha256: d97130b6df212b320b2b4ecf93340e11cb7b66b5d659ea4b0d2fbd28c7b89641
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DestroyShapeBatch

## Declaration

```csharp
public static void DestroyShapeBatch(ReadOnlySpan<PhysicsShape> shapes,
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
Owned shapes will produce a warning and will not be destroyed ([PhysicsShape.SetOwner](LowLevelPhysics2D.PhysicsShape.SetOwner.md)).
See [MassConfiguration](LowLevelPhysics2D.PhysicsBody.MassConfiguration.md).
