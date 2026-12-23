---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent-contactId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent-contactId.html"
source_sha256: 0518605c5e4472c4278648ee21edf88d44f0ab6ce5ef5b24c1dddb7006782901
---

# [PhysicsEvents.ContactBeginEvent](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.md).contactId

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactId contactId;
```

### Description

The unique Id of the contact.
This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with [PhysicsShape.ContactId.isValid](LowLevelPhysics2D.PhysicsShape.ContactId-isValid.md).
