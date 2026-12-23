---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactEndEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-contactEndEvents.html"
source_sha256: 9cc50d23b5a60461ae3b4a5408591429893b2986c77628f252865ae66ae6d7fd
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).contactEndEvents

## Declaration

```csharp
public ReadOnlySpan<ContactEndEvent> contactEndEvents;
```

### Description

Get the contact end events from the last simulation.
The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)).
The [Contact](LowLevelPhysics2D.PhysicsShape.Contact.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see LowLevelPhysics2D.PhysicsShape.Contact.isValid).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [ContactEndEvent](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.md).
