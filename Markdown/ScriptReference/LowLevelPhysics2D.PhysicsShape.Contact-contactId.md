---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.Contact-contactId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.Contact-contactId.html"
source_sha256: f8592c52b7a8e947dc81e1dc7ef4c4a3285d413c1ff0ee3573f804d62bd8cd10
---

# [PhysicsShape.Contact](LowLevelPhysics2D.PhysicsShape.Contact.md).contactId

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsShape.ContactId contactId;
```

### Description

The unique Id of this contact.
This contact is volatile and may be destroyed automatically when the world is modified or simulated therefore it should always be checked for validity with ContactId.isValid.
