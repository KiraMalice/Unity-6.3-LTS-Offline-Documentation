---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactBeginEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactBeginEvents.html"
source_sha256: f3b34d975ff92711ed5a8b65aa233f0715163011925fd534f5ed7ef1bf54c078
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).contactBeginEvents

## Declaration

```csharp
public ReadOnlySpan<ContactBeginEvent> contactBeginEvents;
```

### Description

Get the contact begin events from the last simulation.
The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)).
The [Contact](LowLevelPhysics2D.PhysicsShape.Contact.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see LowLevelPhysics2D.PhysicsShape.Contact.isValid).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [ContactBeginEvent](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.md).
