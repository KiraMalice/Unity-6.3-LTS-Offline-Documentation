---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsEvents.html"
source_sha256: 483d2d2dc609ef7a09c081f733d5ee51701a837d7c7f5256d839be4a44e85fe9
---

# PhysicsEvents

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Various events that can be retrieved during and after the simulation has completed.
See [PhysicsWorld.Simulate](LowLevelPhysics2D.PhysicsWorld.Simulate.md) and [PhysicsWorld.Simulate](LowLevelPhysics2D.PhysicsWorld.Simulate.md).

### Events

| Event | Description |
| --- | --- |
| [PostSimulate](LowLevelPhysics2D.PhysicsEvents.PostSimulate.md) | Event callback for a post-simulate event. This is called after the simulation has finished running and is always called on the main-thread. See PostSimulateEventHandler. |
| [PreSimulate](LowLevelPhysics2D.PhysicsEvents.PreSimulate.md) | Event callback for a pre-simulate event. This is called prior to the simulation running and is always called on the main-thread. See PreSimulateEventHandler. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PostSimulateEventHandler](LowLevelPhysics2D.PhysicsEvents.PostSimulateEventHandler.md) | Event handler for a post-simulate event callback. This is called after the simulation has finished running and is always called on the main-thread. See PhysicsWorld and PhysicsEvents.PostSimulate. |
| [PreSimulateEventHandler](LowLevelPhysics2D.PhysicsEvents.PreSimulateEventHandler.md) | Event handler for a pre-simulate event callback. This is called prior to the simulation running and is always called on the main-thread. See PhysicsWorld and PhysicsEvents.PreSimulate. |
