---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.html"
source_sha256: 538d4adb93724e06531819ae93c195f2343a152b83e9c37463d738b75083399a
---

# IContactCallback

interface in
UnityEngine.LowLevelPhysics2D

## Declaration

```csharp

```

### Description

An interface that when implemented by a UnityEngine.Object, can be called as a target by [PhysicsWorld.SendContactCallbacks](LowLevelPhysics2D.PhysicsWorld.SendContactCallbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnContactBegin2D](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactBegin2D.md) | Called when a ContactBeginEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
| [OnContactEnd2D](LowLevelPhysics2D.PhysicsCallbacks.IContactCallback.OnContactEnd2D.md) | Called when a ContactEndEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
