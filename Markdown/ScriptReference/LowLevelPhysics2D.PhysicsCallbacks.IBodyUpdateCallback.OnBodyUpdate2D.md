---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.OnBodyUpdate2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.OnBodyUpdate2D.html"
source_sha256: 5977b338cca9d3c350f648d3611a050afc0c9d1930f8c2fe20567a66e7da1ac8
---

# [PhysicsCallbacks.IBodyUpdateCallback](LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.md).OnBodyUpdate2D

## Declaration

```csharp
public void OnBodyUpdate2D(LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent bodyUpdateEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bodyUpdateEvent | The event that occurred. |

### Description

Called when a [BodyUpdateEvent](LowLevelPhysics2D.PhysicsEvents.BodyUpdateEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
