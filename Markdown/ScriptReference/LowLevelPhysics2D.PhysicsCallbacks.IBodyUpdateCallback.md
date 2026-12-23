---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.html"
source_sha256: 14924bbf49b0a06e45e3fb681dec3f58ebbbec810a9d291a1b1d3af18fbcafda
---

# IBodyUpdateCallback

interface in
UnityEngine.LowLevelPhysics2D

## Declaration

```csharp

```

### Description

An interface that when implemented by a UnityEngine.Object, can be called as a target by [PhysicsWorld.SendBodyUpdateCallbacks](LowLevelPhysics2D.PhysicsWorld.SendBodyUpdateCallbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnBodyUpdate2D](LowLevelPhysics2D.PhysicsCallbacks.IBodyUpdateCallback.OnBodyUpdate2D.md) | Called when a BodyUpdateEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
