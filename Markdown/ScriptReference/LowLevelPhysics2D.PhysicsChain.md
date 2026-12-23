---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.html"
source_sha256: cdbb929c14fdbc1fa30cf0406564d37e8962ae215103af91a1480fa2497f626f
---

# PhysicsChain

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A dedicated shape that produces a chain of shapes connected together to produce a continuous surface.
Chain shapes provide a smooth, continuous surface that will not produce "ghost" collisions.
A [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) is automatically destroyed when the body it is in is destroyed. A [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) cannot exist unattached from a body.
This will produce shapes of type [PhysicsShape.ShapeType.ChainSegment](LowLevelPhysics2D.PhysicsShape.ShapeType.ChainSegment.md).

- Chains are one-sided.
- A chain has no mass therefore should ideally be used on static bodies.
- A chain can have a counter-clockwise winding order (normal points right of segment direction).
- A chain is either a loop or open.
- A chain must have at least 4 points.
- The distance between any two points must be greater than [PhysicsWorld.linearSlop](LowLevelPhysics2D.PhysicsWorld-linearSlop.md).
- A chain should not self intersect (this is not validated).
- An open chain has no collision on the first and final edge.
- You may overlap two open chains on their first three and/or last three points to get smooth collision.

### Properties

| Property | Description |
| --- | --- |
| [aabb](LowLevelPhysics2D.PhysicsChain-aabb.md) | Get the world AABB that bounds this chain. The bounds of the shape is inflated slightly due to speculative collision detection. The inflation is smaller on Static shape types however it is not zero due to time-of-impact collision detection. If an exact AABB is required then you can retrieve that via the shape geometry. |
| [body](LowLevelPhysics2D.PhysicsChain-body.md) | The body which the chain is attached to. |
| [bounciness](LowLevelPhysics2D.PhysicsChain-bounciness.md) | The bounciness of the chain. Usually this is within the range [0, 1]. Values higher than 1 will result in energy being added which can lead to an unstable simulation. |
| [bouncinessMixing](LowLevelPhysics2D.PhysicsChain-bouncinessMixing.md) | Defines the method used when mixing the bounciness values of two shapes to form a shape contact. This is assigned to the current PhysicsShape.surfaceMaterial. |
| [callbackTarget](LowLevelPhysics2D.PhysicsChain-callbackTarget.md) | Get/Set the System.Object that callbacks for the shapes owned by this chain will be sent to. Care should be taken with any System.Object assigned as a callback target that isn't a UnityEngine.Object as this assignment will not in itself keep the object alive and can be garbage collected. To avoid this, you should have at least a single reference to the object in your code. This includes the following events: A ContactFilterEvent with call IContactFilterCallback.A PreSolveEvent with call IPreSolveCallback.A TriggerBeginEvent with call ITriggerCallback.A TriggerEndEvent with call ITriggerCallback.A ContactBeginEvent with call IContactCallback.A ContactEndEvent with call IContactCallback. |
| [friction](LowLevelPhysics2D.PhysicsChain-friction.md) | The friction of the owned chain shapes. Usually this is within the range [0, 1]. Values higher than 1 will result in energy being added which can lead to an unstable simulation. |
| [frictionMixing](LowLevelPhysics2D.PhysicsChain-frictionMixing.md) | Defines the method used when mixing the friction values of two shapes to form a shape contact. This is assigned to the current PhysicsShape.surfaceMaterial. |
| [isOwned](LowLevelPhysics2D.PhysicsChain-isOwned.md) | Get if the chain is owned. See PhysicsChain.SetOwner. |
| [isValid](LowLevelPhysics2D.PhysicsChain-isValid.md) | Check if the shape is valid. |
| [ownerUserData](LowLevelPhysics2D.PhysicsChain-ownerUserData.md) | Get PhysicsUserData that can be used for any purpose, typically by the owner only. |
| [segmentCount](LowLevelPhysics2D.PhysicsChain-segmentCount.md) | Get the number of Chain segments that this chain has created and owns. See PhysicsShape.ShapeType.ChainSegment. |
| [userData](LowLevelPhysics2D.PhysicsChain-userData.md) | Get/Set PhysicsUserData that can be used for any purpose. The physics system doesn't use this data, it is entirely for custom use. |
| [world](LowLevelPhysics2D.PhysicsChain-world.md) | Get the world the chain is attached to. |

### Public Methods

| Method | Description |
| --- | --- |
| [CastRay](LowLevelPhysics2D.PhysicsChain.CastRay.md) | Check if a ray intersects the chain. See CastResult. |
| [CastShape](LowLevelPhysics2D.PhysicsChain.CastShape.md) | Calculate if a cast shape intersects the chain. See CastShapeInput and CastResult. |
| [ClosestPoint](LowLevelPhysics2D.PhysicsChain.ClosestPoint.md) | Calculate the closest point on this chain to the specified point. |
| [Destroy](LowLevelPhysics2D.PhysicsChain.Destroy.md) | Destroy the PhysicsChain and all the PhysicsShape.ShapeType.ChainSegment it owns. If the object is owned with PhysicsChain.SetOwner then you must provide the owner key it returned. Failing to do so will return a warning and the chain will not be destroyed. The lifetime of the specified owner object is not linked to this chain i.e. this chain will still be owned by the owner object, even if it is destroyed. This is the only way to destroy shapes of type PhysicsShape.ShapeType.ChainSegment if they were created by a PhysicsChain. |
| [GetOwner](LowLevelPhysics2D.PhysicsChain.GetOwner.md) | Get the owner object associated with this chain as specified using PhysicsChain.SetOwner. |
| [GetSegmentIndex](LowLevelPhysics2D.PhysicsChain.GetSegmentIndex.md) | Get the index of the specified Chain Segment PhysicsShape. |
| [GetSegments](LowLevelPhysics2D.PhysicsChain.GetSegments.md) | Get all the Chain segments that this chain has created and owns. |
| [SetOwner](LowLevelPhysics2D.PhysicsChain.SetOwner.md) | Set the (optional) owner object associated with this chain and return an owner key that must be specified when destroying the shape with PhysicsChain.Destroy. The physics system provides access to all objects, including the ability to destroy them so this feature can be used to stop accidental destruction of objects that are owned by other objects. You can only set the owner once, multiple attempts will produce a warning. It is also valid to not specify an owner object (NULL) to simply gain an owner key however it can be useful, if simply for debugging purposes and discovery, to know which object is the owner. |
| [SetOwnerUserData](LowLevelPhysics2D.PhysicsChain.SetOwnerUserData.md) | Set PhysicsUserData that can be used for any purpose, typically by the owner only. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](LowLevelPhysics2D.PhysicsChain.Create.md) | Create a Chain of multiple shapes attached to the specified body which itself is within a world. |
