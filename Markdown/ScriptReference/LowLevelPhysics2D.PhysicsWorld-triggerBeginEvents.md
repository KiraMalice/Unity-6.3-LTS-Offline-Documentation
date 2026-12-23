---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-triggerBeginEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-triggerBeginEvents.html"
source_sha256: 32742ba88615dff32aff03a93ef41ba42cd4b8a5f3459d0111152aae070a4651
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).triggerBeginEvents

## Declaration

```csharp
public ReadOnlySpan<TriggerBeginEvent> triggerBeginEvents;
```

### Description

Get the trigger begin events from the last simulation.
The [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsShape.isValid](LowLevelPhysics2D.PhysicsShape-isValid.md)).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [TriggerBeginEvent](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent.md).
