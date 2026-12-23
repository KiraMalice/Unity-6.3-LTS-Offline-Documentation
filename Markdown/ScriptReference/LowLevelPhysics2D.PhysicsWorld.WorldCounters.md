---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.WorldCounters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.WorldCounters.html"
source_sha256: b4326592f447e737a0d2a9bbf3c3a8913d06f184f01e0881e438d6c624a02bfd
---

# WorldCounters

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

PhysicsWorld counters that give details of the world simulation size.

### Properties

| Property | Description |
| --- | --- |
| [bodyCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-bodyCount.md) | The number of all body types. |
| [broadphaseHeight](LowLevelPhysics2D.PhysicsWorld.WorldCounters-broadphaseHeight.md) | The broadphase tree height for both Dynamic and Kinematic bodies. |
| [contactCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-contactCount.md) | The number of contacts. |
| [islandCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-islandCount.md) | The number of islands. |
| [jointCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-jointCount.md) | The number of joints. |
| [memoryUsed](LowLevelPhysics2D.PhysicsWorld.WorldCounters-memoryUsed.md) | The total byte allocation used by the physics system. |
| [shapeCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-shapeCount.md) | The number of shapes. |
| [stackUsed](LowLevelPhysics2D.PhysicsWorld.WorldCounters-stackUsed.md) | The number of bytes assigned to the Stack allocator. |
| [staticBroadphaseHeight](LowLevelPhysics2D.PhysicsWorld.WorldCounters-staticBroadphaseHeight.md) | The broadphase tree height for Static bodies. |
| [taskCount](LowLevelPhysics2D.PhysicsWorld.WorldCounters-taskCount.md) | The number of multi-threaded tasks requested solving the simulation. |

### Static Methods

| Method | Description |
| --- | --- |
| [Add](LowLevelPhysics2D.PhysicsWorld.WorldCounters.Add.md) | Add the specified world counters together. |
| [Maximum](LowLevelPhysics2D.PhysicsWorld.WorldCounters.Maximum.md) | Find the maximum values the specified world counters. |
