---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsScene.ResetInterpolationPoses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsScene.ResetInterpolationPoses.html"
source_sha256: 4bdea80f69954a77ac20052838c92c4009fd29b3d666af40b05a08a9a966ad6f
---

# [PhysicsScene](PhysicsScene.md).ResetInterpolationPoses

## Declaration

```csharp
public void ResetInterpolationPoses();
```

### Description

Resets the [Transform](Transform.md) positions of interpolated and extrapolated Rigidbodies in this [PhysicsScene](PhysicsScene.md) to [Rigidbody.position](Rigidbody-position.md) and [Transform](Transform.md) rotations to [Rigidbody.rotation](Rigidbody-rotation.md).

Call this method before simulating to prevent Transform poses of interpolated and extrapolated Rigidbodies from getting synced to the physics system. If multiple [PhysicsScene.Simulate](PhysicsScene.Simulate.md) calls are to be made this frame, it's enough to call this method only once, before the first simulation.  
  
This method is called automatically for the default [PhysicsScene](PhysicsScene.md) and therefore any manual calls on the [Physics.defaultPhysicsScene](Physics-defaultPhysicsScene.md) will fail.  
  
Additional resources: [PhysicsScene.InterpolateBodies](PhysicsScene.InterpolateBodies.md).
