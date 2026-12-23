---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModifiableContactPair.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModifiableContactPair.html"
source_sha256: 578a3100f535158822ea58680560d9f5cddce73646fe9775030bba5cdff453ba
---

# ModifiableContactPair

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

A light-weight proxy that allows to access the contact buffers directly.

### Properties

| Property | Description |
| --- | --- |
| [bodyAngularVelocity](ModifiableContactPair-bodyAngularVelocity.md) | Angular velocity of the first body in the contact pair. |
| [bodyInstanceID](ModifiableContactPair-bodyInstanceID.md) | Instance ID of the first body in this contact pair. |
| [bodyVelocity](ModifiableContactPair-bodyVelocity.md) | Linear velocity of the first body in the contact pair. |
| [colliderInstanceID](ModifiableContactPair-colliderInstanceID.md) | Instance ID of the first Collider in this contact pair. |
| [contactCount](ModifiableContactPair-contactCount.md) | The amount of the contact points generated for this contact pair. |
| [massProperties](ModifiableContactPair-massProperties.md) | Mass-related properties of this contact pair, such as the mass ratio. |
| [otherBodyAngularVelocity](ModifiableContactPair-otherBodyAngularVelocity.md) | Angular velocity of the second body in the contact pair. |
| [otherBodyInstanceID](ModifiableContactPair-otherBodyInstanceID.md) | Instance ID of the second body in this contact pair. |
| [otherBodyVelocity](ModifiableContactPair-otherBodyVelocity.md) | Linear velocity of the second body in the contact pair. |
| [otherColliderInstanceID](ModifiableContactPair-otherColliderInstanceID.md) | Instance ID of the second collider in this contact pair. |
| [otherPosition](ModifiableContactPair-otherPosition.md) | World-space position of the second collider in this contact pair as seen by the solver. |
| [otherRotation](ModifiableContactPair-otherRotation.md) | World-space rotation of the second collider in this contact pair as seen by the solver. |
| [position](ModifiableContactPair-position.md) | World-space position of the first collider in this contact pair as seen by the solver. |
| [rotation](ModifiableContactPair-rotation.md) | World-space rotation of the first collider in this contact pair as seen by the solver. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetBounciness](ModifiableContactPair.GetBounciness.md) | Get the restitution value for the specified contact point in this contact pair. |
| [GetDynamicFriction](ModifiableContactPair.GetDynamicFriction.md) | Get the value of the dynamic friction for a specified contact point in this contact pair. |
| [GetFaceIndex](ModifiableContactPair.GetFaceIndex.md) | Get the index of a face a particular contact point belongs to in this contact pair. Use this with Mesh.triangles. |
| [GetMaxImpulse](ModifiableContactPair.GetMaxImpulse.md) | Get the maximum impulse that the solver can apply at a particular contact point in this contact pair. |
| [GetNormal](ModifiableContactPair.GetNormal.md) | Get the normal at a particular contact point in this contact pair. |
| [GetPoint](ModifiableContactPair.GetPoint.md) | Get the location of a particular contact point in this contact pair. |
| [GetSeparation](ModifiableContactPair.GetSeparation.md) | Get the separation value at a particular contact point in this contact pair. |
| [GetStaticFriction](ModifiableContactPair.GetStaticFriction.md) | Get the static friction coefficient at a particular point of the contact pair. |
| [GetTargetVelocity](ModifiableContactPair.GetTargetVelocity.md) | Get the target velocity the solver should aim reaching at a particular contact point in this contact pair. |
| [IgnoreContact](ModifiableContactPair.IgnoreContact.md) | Ignore the specified contact point in this contact pair. |
| [SetBounciness](ModifiableContactPair.SetBounciness.md) | Set the restitution value for the specified contact point in this contact pair. |
| [SetDynamicFriction](ModifiableContactPair.SetDynamicFriction.md) | Set the value of the dynamic friction for a specified contact point in this contact pair. |
| [SetMaxImpulse](ModifiableContactPair.SetMaxImpulse.md) | Set the maximum impulse that the solver can apply at a particular contact point in this contact pair. |
| [SetNormal](ModifiableContactPair.SetNormal.md) | Set the normal at a particular contact point in this contact pair. |
| [SetPoint](ModifiableContactPair.SetPoint.md) | Set the location of a particular contact point in this contact pair. |
| [SetSeparation](ModifiableContactPair.SetSeparation.md) | Set the separation value at a particular contact point in this contact pair. |
| [SetStaticFriction](ModifiableContactPair.SetStaticFriction.md) | Set the static friction coefficient at a particular point of the contact pair. |
| [SetTargetVelocity](ModifiableContactPair.SetTargetVelocity.md) | Set the target velocity the solver should aim reaching at a particular contact point in this contact pair. |
