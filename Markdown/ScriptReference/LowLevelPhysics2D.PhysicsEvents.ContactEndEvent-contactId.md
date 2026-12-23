---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactEndEvent-contactId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactEndEvent-contactId.html"
source_sha256: fefb15374ec478419116c10d29c8779c5683b60b97e4a7953942c82cb206950b
---

# [PhysicsEvents.ContactEndEvent](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.md).contactId

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactId contactId;
```

### Description

The unique Id of the contact.
This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with [PhysicsShape.ContactId.isValid](LowLevelPhysics2D.PhysicsShape.ContactId-isValid.md).
