---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactEnd2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactEnd2D.html"
source_sha256: 358ef39c7bb09d079291bd1b9ec7c089650d6b80c7f1909efeb93aa2a181b76b
---

# [PhysicsCallbacks.IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md).OnContactEnd2D

## Declaration

```csharp
public void OnContactEnd2D(LowLevelPhysics2D.PhysicsEvents.ContactEndEvent endEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| endEvent | The event that occurred. |

### Description

Called when a [ContactEndEvent](LowLevelPhysics2D.PhysicsEvents.ContactEndEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
