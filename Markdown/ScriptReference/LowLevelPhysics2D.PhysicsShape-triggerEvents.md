---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-triggerEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-triggerEvents.html"
source_sha256: 4b61d200e705ce877654c15520a1439c2142d837389c911db283f7f610668f69
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).triggerEvents

## Declaration

```csharp
public bool triggerEvents;
```

### Description

Controls whether this shape produces triggers events which can be retrieved after the simulation has completed.
A trigger event is only produced if both shapes involved have their triggerEvents enabled.
A trigger event will produce a [ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md) to the [PhysicsShape.callbackTarget](LowLevelPhysics2D.PhysicsShape-callbackTarget.md) for both shapes involved.
