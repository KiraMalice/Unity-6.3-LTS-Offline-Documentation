---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D.CanContact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D.CanContact.html"
source_sha256: 59f3fcf45333a4f2fedcb1433a33fb46ac88a234adc63ac3cad024f324b64f88
---

# [Collider2D](Collider2D.md).CanContact

## Declaration

```csharp
public bool CanContact(Collider2D collider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collider | The other Collider that is to be checked to see if it can contact the current Collider. |

### Returns

**bool**
Returns `true` if both Colliders can contact each other otherwise `false` indicating that they cannot contact each other.

### Description

This method determines if both Colliders can ever come into contact.

Determining if Colliders can come into contact involves multiple checks including:

- Each [Collider2D](Collider2D.md) must be active and enabled. See [Behaviour.isActiveAndEnabled](Behaviour-isActiveAndEnabled.md).
- Each [Collider2D](Collider2D.md) must be on a [GameObject](GameObject.md) that is in the same [PhysicsScene2D](PhysicsScene2D.md). By default, this is true but see [PhysicsSceneExtensions2D.GetPhysicsScene2D](PhysicsSceneExtensions2D.GetPhysicsScene2D.md) and [LocalPhysicsMode.Physics2D](SceneManagement.LocalPhysicsMode.Physics2D.md).
- Each [Collider2D](Collider2D.md) that is attached to a Rigidbody2D must have a compatible [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md). For instance [RigidbodyType2D.Static](RigidbodyType2D.Static.md) cannot contact another [RigidbodyType2D.Static](RigidbodyType2D.Static.md). Without a [Rigidbody2D](Rigidbody2D.md), the [Collider2D](Collider2D.md) is implicitly Static. Kinematic vs Kinematic/Static will only contact if [Rigidbody2D.useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md) is enabled.
- The [Collider2D](Collider2D.md) will not contact if they are specified using [Physics2D.IgnoreCollision](Physics2D.IgnoreCollision.md).
- The [Collider2D](Collider2D.md) will not contact if they are part of an [Effector2D](Effector2D.md) that is using [Effector2D.useColliderMask](Effector2D-useColliderMask.md).
- The [Collider2D](Collider2D.md) will not contact if their layer collision (in the Layer Collision Matrix) is set to not contact unless overriden using the [Rigidbody2D](Rigidbody2D.md) and [Collider2D](Collider2D.md) layer overrides.

Additional resources: [Collider2D.contactMask](Collider2D-contactMask.md), [Collider2D.includeLayers](Collider2D-includeLayers.md), [Collider2D.excludeLayers](Collider2D-excludeLayers.md), [Rigidbody2D.includeLayers](Rigidbody2D-includeLayers.md) and [Rigidbody2D.excludeLayers](Rigidbody2D-excludeLayers.md).
