---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.html"
source_sha256: 16f3ee9197e424bfb23a99152b9c0293bda7155b742ad57066349b79a825a9e5
---

# ITriggerCallback

interface in
UnityEngine.LowLevelPhysics2D

## Declaration

```csharp

```

### Description

An interface that when implemented by a UnityEngine.Object, can be called as a target by [PhysicsWorld.SendTriggerCallbacks](LowLevelPhysics2D.PhysicsWorld.SendTriggerCallbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnTriggerBegin2D](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerBegin2D.md) | Called when a TriggerBeginEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
| [OnTriggerEnd2D](LowLevelPhysics2D.PhysicsCallbacks.ITriggerCallback.OnTriggerEnd2D.md) | Called when a TriggerEndEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
