---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-triggerEndEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-triggerEndEvents.html"
source_sha256: 7b570d372c17bb4f57057d4c28707f111b466c77cb33519e81874f09fdfd20c1
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).triggerEndEvents

## Declaration

```csharp
public ReadOnlySpan<TriggerEndEvent> triggerEndEvents;
```

### Description

Get the trigger end events from the last simulation.
The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [TriggerEndEvent](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent.md).
