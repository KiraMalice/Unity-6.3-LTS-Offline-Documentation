---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RigidbodyType2D.Static.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RigidbodyType2D.Static.html"
source_sha256: 73a137bec2be05add9b34083ad491591c79990f42b5acf2c4d6df0ae7264faf4
---

# [RigidbodyType2D](RigidbodyType2D.md).Static

## Declaration

```csharp

```

### Description

Sets the [Rigidbody2D](Rigidbody2D.md) to have static behaviour.

Static behaviour stops the [Rigidbody2D](Rigidbody2D.md) from reacting to gravity or applied forces including contacts with any other [Rigidbody2D](Rigidbody2D.md).  
  
This type of [Rigidbody2D](Rigidbody2D.md) should never repositioned explicitly. It is designed to never move.  
  
A static [Rigidbody2D](Rigidbody2D.md) will only collide with a dynamic [Rigidbody2D](Rigidbody2D.md) body type. The exception to this is if [Rigidbody2D.useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md) is set to true in which case it will also collide with any [Kinematic](RigidbodyType2D.Kinematic.md) body types.  
  
When an attached [Collider2D](Collider2D.md) is set to trigger, it will always produce a trigger for any [Collider2D](Collider2D.md) attached to [Dynamic](RigidbodyType2D.Dynamic.md) or [Kinematic](RigidbodyType2D.Kinematic.md) body types.  
  
Additional resources: [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md), [Rigidbody2D.useFullKinematicContacts](Rigidbody2D-useFullKinematicContacts.md).
