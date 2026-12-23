---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerEnd2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerEnd2D.html"
source_sha256: 3fff07acb060a79698e817bd6c41149219e12c55ab1d7fc1b0187041ce9db0a3
---

# [PhysicsCallbacks.ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md).OnTriggerEnd2D

## Declaration

```csharp
public void OnTriggerEnd2D(LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent endEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| endEvent | The event that occurred. |

### Description

Called when a [TriggerEndEvent](LowLevelPhysics2D.PhysicsEvents.TriggerEndEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
