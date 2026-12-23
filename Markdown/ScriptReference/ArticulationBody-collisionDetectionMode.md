---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-collisionDetectionMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-collisionDetectionMode.html"
source_sha256: c3f4d1a1e31dc2367eadb66331044449ba8cd879ac45863910cd4596b68ba501
---

# [ArticulationBody](ArticulationBody.md).collisionDetectionMode

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public CollisionDetectionMode collisionDetectionMode;
```

### Description

The ArticulationBody's collision detection mode.

Use this property to set up an ArticulationBody for continuous collision detection, in order to prevent fast moving objects from passing through other objects without detecting collisions. For best results, set this property to [CollisionDetectionMode.ContinuousDynamic](CollisionDetectionMode.ContinuousDynamic.md) for fast moving objects, and set it to [CollisionDetectionMode.Continuous](CollisionDetectionMode.Continuous.md) for other objects these fast moving objects need to collide with.  
  
Note: These two options have a big impact on the physics engine processing resources. To consume fewer processing resources, you can alternatively use [CollisionDetectionMode.ContinuousSpeculative](CollisionDetectionMode.ContinuousSpeculative.md) (which you can also use on kinematic objects). However, if you don't have issues with collisions of fast objects, you should leave this property set to the default value [CollisionDetectionMode.Discrete](CollisionDetectionMode.Discrete.md).  
  
Restriction: You can use Continuous Collision Detection only for ArticulationBodies with Sphere-, Capsule- or BoxColliders.  
  
 Additional resources: [CollisionDetectionMode](CollisionDetectionMode.md).
