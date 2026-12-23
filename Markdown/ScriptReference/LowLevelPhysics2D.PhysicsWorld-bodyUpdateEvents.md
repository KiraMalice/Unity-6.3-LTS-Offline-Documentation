---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-bodyUpdateEvents.html"
source_sha256: 41ceb4c6046a51e42fec72cdf136cca30c7784607ade8d0655933c9a7e56ad60
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).bodyUpdateEvents

## Declaration

```csharp
public ReadOnlySpan<BodyUpdateEvent> bodyUpdateEvents;
```

### Description

Get the body events from the last simulation.
The [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md) objects returned should be checked to see if they are valid before accessing as they may have been deleted since this event was produced (see [PhysicsBody.isValid](LowLevelPhysics2D.PhysicsBody-isValid.md)).
Any change to the world state can invalidate this data so referring to this data afterwards may cause an unavoidable crash!
It is recommended that you immediately extract what information you need and not directly reference the returned data.
See [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md).
