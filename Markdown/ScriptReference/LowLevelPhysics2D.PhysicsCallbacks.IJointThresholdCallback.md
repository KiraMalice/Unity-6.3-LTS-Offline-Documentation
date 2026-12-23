---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.html"
source_sha256: e3ce2d5cb6e254628accfd7ad3e203be8fb8509105ff8998698f8e50f0b09eb0
---

# IJointThresholdCallback

interface in
UnityEngine.LowLevelPhysics2D

## Declaration

```csharp

```

### Description

An interface that when implemented by a UnityEngine.Object, can be called as a target by [PhysicsWorld.SendJointThresholdCallbacks](LowLevelPhysics2D.PhysicsWorld.SendJointThresholdCallbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnJointThreshold2D](LowLevelPhysics2D.PhysicsCallbacks.IJointThresholdCallback.OnJointThreshold2D.md) | Called when a JointThresholdEvent for the object occurs. This will always be called on the main-thread after the simulation has finished. |
