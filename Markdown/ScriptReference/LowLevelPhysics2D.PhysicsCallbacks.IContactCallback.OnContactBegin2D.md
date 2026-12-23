---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactBegin2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactBegin2D.html"
source_sha256: 26e3f0896d9a02186544bab6acdf72eb46c6f844900dc8f3a04f4cf99434607d
---

# [PhysicsCallbacks.IContactCallback](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.md).OnContactBegin2D

## Declaration

```csharp
public void OnContactBegin2D(LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent beginEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| beginEvent | The event that occurred. |

### Description

Called when a [ContactBeginEvent](LowLevelPhysics2D.PhysicsEvents.ContactBeginEvent.md) for the object occurs.
This will always be called on the main-thread after the simulation has finished.
