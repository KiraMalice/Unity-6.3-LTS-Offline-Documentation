---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-contactId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.ContactHitEvent-contactId.html"
source_sha256: b7c4f49387f713fdbd66f280d59d1084b9a7a0c54c11dbac90a62611f999a57e
---

# [PhysicsEvents.ContactHitEvent](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent.md).contactId

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactId contactId;
```

### Description

The unique Id of the contact.
This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with [PhysicsShape.ContactId.isValid](LowLevelPhysics2D.PhysicsShape.ContactId-isValid.md).
