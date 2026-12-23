---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerBegin2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerBegin2D.html"
source_sha256: efc1bc5e8e3e674f619b4cc3dae9b0e587a3418292f0f7b7d2e58c402b16cdd3
---

# [PhysicsCallbacks.ITriggerCallback](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.md).OnTriggerBegin2D

## Declaration

```csharp
public void OnTriggerBegin2D(LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent beginEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| beginEvent | The event that occurred. |

### Description

Called when a [TriggerBeginEvent](LowLevelPhysics2D.PhysicsEvents.TriggerBeginEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
