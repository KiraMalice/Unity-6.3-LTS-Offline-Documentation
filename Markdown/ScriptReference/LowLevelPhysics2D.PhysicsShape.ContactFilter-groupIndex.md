---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter-groupIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.ContactFilter-groupIndex.html"
source_sha256: 6145871590613924dacd5f9c4660890f42d390ae52d7e225fccd6b4af5e70758
---

# [PhysicsShape.ContactFilter](LowLevelPhysics2D.PhysicsShape.ContactFilter.md).groupIndex

## Declaration

```csharp
public int groupIndex;
```

### Description

Collision groups allow a certain group of objects to never collide (negative) or always collide (positive).
A group index of zero has no effect. A non-zero group always overrides the category/contacts masks.
The rules for two shapes coming into contact are:

- If either shape has a group of zero then the group is ignored and the category/contacts masks are used.
- If both shapes have a non-zero but different group then the category/contacts masks are used.
- If both shapes have an identical and positive group then they will always produce a contact.
- If both shapes have an identical and negative group then they will never produce a contact.
