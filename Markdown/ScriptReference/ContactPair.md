---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPair.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPair.html"
source_sha256: f21b18366f5c9dbe285247acd14636f2164e6bd47ecfe51d946504cc6a30f3d7
---

# ContactPair

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

A pair of Colliders that belong to the bodies in the parent [ContactPairHeader](ContactPairHeader.md) struct.

Contains an array of [ContactPairPoint](ContactPairPoint.md)s that can be retrieved using the [GetContactPoint](ContactPair.GetContactPoint.md) method.

### Properties

| Property | Description |
| --- | --- |
| [collider](ContactPair-collider.md) | The first Collider component of the ContactPair. |
| [colliderEntityId](ContactPair-colliderEntityId.md) | EntityId of the first Collider in the ContactPair. |
| [contactCount](ContactPair-contactCount.md) | The number of ContactPairPoints that this pair contains. |
| [impulseSum](ContactPair-impulseSum.md) | Total impulse sum of the pair. |
| [isCollisionEnter](ContactPair-isCollisionEnter.md) | Whether or not this pair is equivalent to a pair reported in MonoBehaviour.OnCollisionEnter events. |
| [isCollisionExit](ContactPair-isCollisionExit.md) | Whether or not this pair is equivalent to a pair reported in MonoBehaviour.OnCollisionExit events. |
| [isCollisionStay](ContactPair-isCollisionStay.md) | Whether or not this pair is equivalent to a pair reported in MonoBehaviour.OnCollisionStay events. |
| [otherCollider](ContactPair-otherCollider.md) | The second Collider component of the ContactPair. |
| [otherColliderEntityId](ContactPair-otherColliderEntityId.md) | EntityId of the second Collider in the ContactPair. |

### Public Methods

| Method | Description |
| --- | --- |
| [CopyToNativeArray](ContactPair.CopyToNativeArray.md) | Copies the internal ContactPairPoint buffer to the provided buffer. |
| [GetContactPoint](ContactPair.GetContactPoint.md) | Gets the ContactPairPoint at the provided index of this pair. |
| [GetContactPointFaceIndex](ContactPair.GetContactPointFaceIndex.md) | Get the index of a face that a particular contact point belongs to in this ContactPairPoint. |
