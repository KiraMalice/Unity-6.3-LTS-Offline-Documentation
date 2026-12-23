---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPairHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPairHeader.html"
source_sha256: 3da9ccffee5e9d7d433e5de5e32d158ea0602fd6edf18d466862b22ee2b1a376
---

# ContactPairHeader

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

A header struct which contains colliding bodies.

This struct contains an array of [ContactPair](ContactPair.md)s that can be retrieved with the [GetContactPair](ContactPairHeader.GetContactPair.md) method.

### Properties

| Property | Description |
| --- | --- |
| [body](ContactPairHeader-body.md) | The first Rigidbody or ArticulationBody in the pair. |
| [bodyAngularVelocity](ContactPairHeader-bodyAngularVelocity.md) | Angular velocity of the first Rigidbody or the ArticulationBody in the pair at the moment of collision. |
| [bodyEntityId](ContactPairHeader-bodyEntityId.md) | EntityId of the first Rigidbody or the ArticualtionBody in the pair. |
| [bodyLinearVelocity](ContactPairHeader-bodyLinearVelocity.md) | Linear velocity of the first Rigidbody or the ArticulationBody in the pair at the moment of collision. |
| [otherBody](ContactPairHeader-otherBody.md) | The second Rigidbody or ArticulationBody in the pair. |
| [otherBodyAngularVelocity](ContactPairHeader-otherBodyAngularVelocity.md) | Angular velocity of the second Rigidbody or the ArticulationBody in the pair at the moment of collision. |
| [otherBodyEntityId](ContactPairHeader-otherBodyEntityId.md) | EntityId of the second Rigidbody or the ArticulationBody in the pair. |
| [otherBodyLinearVelocity](ContactPairHeader-otherBodyLinearVelocity.md) | Linear velocity of the second Rigidbody or the ArticulationBody in the pair at the moment of collision. |
| [pairCount](ContactPairHeader-pairCount.md) | Number of ContactPairs that this header contains. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetContactPair](ContactPairHeader.GetContactPair.md) | Gets the ContactPair at index of this pair header. |
