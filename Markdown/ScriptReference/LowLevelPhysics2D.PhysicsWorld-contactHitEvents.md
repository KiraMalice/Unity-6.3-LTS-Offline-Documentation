---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactHitEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactHitEvents.html"
source_sha256: 909f0eb1db6d552cc3c41bfd12da569a5cd5152acbb3acdea0a8b6f29b627ad6
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).contactHitEvents

## Declaration

```csharp
public ReadOnlySpan<ContactHitEvent> contactHitEvents;
```

### Description

Get the contact hit events from the last simulation.
The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [ContactHitEvent](LowLevelPhysics2D.PhysicsEvents.ContactHitEvent.md).
