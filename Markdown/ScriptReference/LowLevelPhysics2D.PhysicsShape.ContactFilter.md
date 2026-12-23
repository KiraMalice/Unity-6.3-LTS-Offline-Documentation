---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter.html"
source_sha256: c0e98d1cb0c0207b3592372d7e870ff42cb4a9ce50d9724de313dae8dda0d07a
---

# ContactFilter

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A contact filter is used to control what contacts are created when intersecting other shapes.
A contact filter contains a filter with the addition of a group index allowing overrides to the filter.

### Static Properties

| Property | Description |
| --- | --- |
| [DefaultCategories](LowLevelPhysics2D.PhysicsShape.ContactFilter.DefaultCategories.md) | The default categories used. |
| [DefaultContacts](LowLevelPhysics2D.PhysicsShape.ContactFilter.DefaultContacts.md) | The default contacts used. |
| [defaultFilter](LowLevelPhysics2D.PhysicsShape.ContactFilter-defaultFilter.md) | Get a default contact filter that contacts everything. |
| [Everything](LowLevelPhysics2D.PhysicsShape.ContactFilter.Everything.md) | Get a contact filter that is all categories and contacts everything. |

### Properties

| Property | Description |
| --- | --- |
| [categories](LowLevelPhysics2D.PhysicsShape.ContactFilter-categories.md) | The categories this object is in. Usually you would only set one bit but multiple are allowed. |
| [contacts](LowLevelPhysics2D.PhysicsShape.ContactFilter-contacts.md) | The categories this object will produce contacts with. |
| [groupIndex](LowLevelPhysics2D.PhysicsShape.ContactFilter-groupIndex.md) | Collision groups allow a certain group of objects to never collide (negative) or always collide (positive). A group index of zero has no effect. A non-zero group always overrides the category/contacts masks. The rules for two shapes coming into contact are: If either shape has a group of zero then the group is ignored and the category/contacts masks are used.If both shapes have a non-zero but different group then the category/contacts masks are used.If both shapes have an identical and positive group then they will always produce a contact.If both shapes have an identical and negative group then they will never produce a contact. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShape.ContactFilter](LowLevelPhysics2D.PhysicsShape.ContactFilter-ctor.md) | Create a contact filter. |
