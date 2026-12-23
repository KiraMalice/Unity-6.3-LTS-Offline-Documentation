---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.Contact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.Contact.html"
source_sha256: dbf302b31dde3aebbd092417b57f1d431956f6b0243afb4dea3db2c3dc4069a3
---

# Contact

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The contact between two shapes. By convention the manifold normal points from shape A to shape B.
See [PhysicsBody.GetContacts](LowLevelPhysics2D.PhysicsBody.GetContacts.md) and [PhysicsShape.GetContacts](LowLevelPhysics2D.PhysicsShape.GetContacts.md).

### Properties

| Property | Description |
| --- | --- |
| [contactId](LowLevelPhysics2D.PhysicsShape.Contact-contactId.md) | The unique Id of this contact. This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with ContactId.isValid. |
| [manifold](LowLevelPhysics2D.PhysicsShape.Contact-manifold.md) | The contact manifold describing the contact. |
| [shapeA](LowLevelPhysics2D.PhysicsShape.Contact-shapeA.md) | One of the shapes involved in the contact. |
| [shapeB](LowLevelPhysics2D.PhysicsShape.Contact-shapeB.md) | The other shape involved in the contact. |
