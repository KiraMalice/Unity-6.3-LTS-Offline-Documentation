---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.PreSimulateEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.PreSimulateEventHandler.html"
source_sha256: 6cdb8acbe26e38f365e865dd9e9c8d776cbbd8573ead90ea548e49d7e97a8f8a
---

# [PhysicsEvents](LowLevelPhysics2D.PhysicsEvents.md).PreSimulateEventHandler

## Declaration

```csharp
public delegate void PreSimulateEventHandler(LowLevelPhysics2D.PhysicsWorld world,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world which is about to be simulated. |
| deltaTime | The amount of time the world will be forward simulated. |

### Description

Event handler for a pre-simulate event callback.
This is called prior to the simulation running and is always called on the main-thread.
See [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) and [PhysicsEvents.PreSimulate](LowLevelPhysics2D.PhysicsEvents.PreSimulate.md).
