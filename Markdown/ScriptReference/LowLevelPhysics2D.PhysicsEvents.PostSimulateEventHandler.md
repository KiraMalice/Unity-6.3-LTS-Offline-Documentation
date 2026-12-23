---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.PostSimulateEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.PostSimulateEventHandler.html"
source_sha256: bc3332e51dd81f5e631550a3db7b7858ad24a7330ae67fe6d562ae98b5e712d2
---

# [PhysicsEvents](LowLevelPhysics2D.PhysicsEvents.md).PostSimulateEventHandler

## Declaration

```csharp
public delegate void PostSimulateEventHandler(LowLevelPhysics2D.PhysicsWorld world,
float deltaTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world that has just been simulated. |
| deltaTime | The amount of time the world was forward simulated. |

### Description

Event handler for a post-simulate event callback.
This is called after the simulation has finished running and is always called on the main-thread.
See [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) and [PhysicsEvents.PostSimulate](LowLevelPhysics2D.PhysicsEvents.PostSimulate.md).
