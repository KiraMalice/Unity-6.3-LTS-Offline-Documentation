---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RigidbodyType2D.Kinematic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RigidbodyType2D.Kinematic.html"
source_sha256: 6b760505bdf1ab6b09f734e38c378cb0af991d31ab51000b35a2f34ea49780cd
---

# [RigidbodyType2D](RigidbodyType2D.md).Kinematic

## Declaration

```csharp

```

### Description

Sets the [Rigidbody2D](Rigidbody2D.md) to have kinematic behaviour.

Kinematic behaviour stops the [Rigidbody2D](Rigidbody2D.md) from reacting to gravity or applied forces including contacts with other [Kinematic](RigidbodyType2D.Kinematic.md) or [Static](RigidbodyType2D.Static.md) [Rigidbody2D](Rigidbody2D.md).  
  
This type of [Rigidbody2D](Rigidbody2D.md) can be moved by setting its [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) or [Rigidbody2D.angularVelocity](Rigidbody2D-angularVelocity.md) or by being repositioned explicitly.  
  
A kinematic [Rigidbody2D](Rigidbody2D.md) will only collide with a dynamic [Rigidbody2D](Rigidbody2D.md) body type. The exception to this is if [Rigidbody2D.useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md) is set to true in which case it will collide with all other [Rigidbody2D](Rigidbody2D.md) body types.  
  
When an attached [Collider2D](Collider2D.md) is set to trigger, it will always produce a trigger for any [Collider2D](Collider2D.md) attached to all other [Rigidbody2D](Rigidbody2D.md) body types.  
  
Additional resources: [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md), [Rigidbody2D.useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md).
