---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-collisionDetectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-collisionDetectionMode.html"
source_sha256: ad8c2d310407329802453fe029c080754312f97ee7d3867605b2fceb397288c8
---

# [Rigidbody](Rigidbody.md).collisionDetectionMode

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public CollisionDetectionMode collisionDetectionMode;
```

### Description

The Rigidbody's collision detection mode.

Use this to set up a Rigidbody for continuous collision detection. You can use continuous collision detection to
prevent fast moving objects from passing through other objects without detecting collisions.   
  
For best results, set this value to [CollisionDetectionMode.ContinuousDynamic](CollisionDetectionMode.ContinuousDynamic.md) for fast moving objects. For other objects which these
need to collide with, set it to [CollisionDetectionMode.Continuous](CollisionDetectionMode.Continuous.md). These two options impact physics performance. Alternatively,
you can use [CollisionDetectionMode.ContinuousSpeculative](CollisionDetectionMode.ContinuousSpeculative.md), which has less of an impact on performance and can also be used on kinematic
objects. If you don't have issues with collisions of fast objects, leave it set to the default value of [CollisionDetectionMode.Discrete](CollisionDetectionMode.Discrete.md).  
  
Continuous Collision Detection is only supported for Rigidbodies with Sphere-, Capsule- or BoxColliders.
Additional resources: [CollisionDetectionMode](CollisionDetectionMode.md).
