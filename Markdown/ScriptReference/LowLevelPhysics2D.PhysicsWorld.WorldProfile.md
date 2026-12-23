---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.WorldProfile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.WorldProfile.html"
source_sha256: 1b4b5e4d1fdd13d8f7e1cae3b19969de84c606e0f98df962628e856740a19d92
---

# WorldProfile

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

PhysicsWorld profile that contains the timings of specific world simulation stages. All times are in milliseconds.

### Properties

| Property | Description |
| --- | --- |
| [applyBounciness](LowLevelPhysics2D.PhysicsWorld.WorldProfile-applyBounciness.md) | Time spent applying bounciness. |
| [bodyTransforms](LowLevelPhysics2D.PhysicsWorld.WorldProfile-bodyTransforms.md) | Time spent updating body transforms. |
| [broadphaseUpdates](LowLevelPhysics2D.PhysicsWorld.WorldProfile-broadphaseUpdates.md) | Time spent refitting the broadphase. |
| [contactPairs](LowLevelPhysics2D.PhysicsWorld.WorldProfile-contactPairs.md) | Time spent updating collision pairs and creating contacts. |
| [contactUpdates](LowLevelPhysics2D.PhysicsWorld.WorldProfile-contactUpdates.md) | Time spent updating contacts. |
| [fastTriggers](LowLevelPhysics2D.PhysicsWorld.WorldProfile-fastTriggers.md) | Time spent calculate fast triggers for bodies. |
| [hitEvents](LowLevelPhysics2D.PhysicsWorld.WorldProfile-hitEvents.md) | Time spent generating contact hit events. |
| [integrateTransforms](LowLevelPhysics2D.PhysicsWorld.WorldProfile-integrateTransforms.md) | Time spent integrating transforms. |
| [integrateVelocities](LowLevelPhysics2D.PhysicsWorld.WorldProfile-integrateVelocities.md) | Time spent integrating velocities. |
| [jointEvents](LowLevelPhysics2D.PhysicsWorld.WorldProfile-jointEvents.md) | Time spent generating joint threshold events. |
| [prepareConstraints](LowLevelPhysics2D.PhysicsWorld.WorldProfile-prepareConstraints.md) | Time spent preparing joint and contact constraints. |
| [prepareStages](LowLevelPhysics2D.PhysicsWorld.WorldProfile-prepareStages.md) | Time spent preparing simulation stages. |
| [relaxImpulses](LowLevelPhysics2D.PhysicsWorld.WorldProfile-relaxImpulses.md) | Time spent relaxing constraint impulses. |
| [simulationStep](LowLevelPhysics2D.PhysicsWorld.WorldProfile-simulationStep.md) | Time spent stepping the simulation forward. |
| [sleepIslands](LowLevelPhysics2D.PhysicsWorld.WorldProfile-sleepIslands.md) | Time spent updating islands that need to sleep. |
| [solveConstraints](LowLevelPhysics2D.PhysicsWorld.WorldProfile-solveConstraints.md) | Time spent solving constraints. |
| [solveContinuous](LowLevelPhysics2D.PhysicsWorld.WorldProfile-solveContinuous.md) | Time spent solving continuous collision detection. |
| [solveImpulses](LowLevelPhysics2D.PhysicsWorld.WorldProfile-solveImpulses.md) | Time spent solving impulses. |
| [solving](LowLevelPhysics2D.PhysicsWorld.WorldProfile-solving.md) | Time spent integrating velocities, solving velocity constraints, and integrating positions. |
| [splitIslands](LowLevelPhysics2D.PhysicsWorld.WorldProfile-splitIslands.md) | Time spent splitting islands because some contacts and/or joints have been removed. |
| [storeImpulses](LowLevelPhysics2D.PhysicsWorld.WorldProfile-storeImpulses.md) | Time spent storing impulses. |
| [updateTriggers](LowLevelPhysics2D.PhysicsWorld.WorldProfile-updateTriggers.md) | Time spent updating triggers. |
| [warmStarting](LowLevelPhysics2D.PhysicsWorld.WorldProfile-warmStarting.md) | Time spent warm-starting. |
| [writeTransforms](LowLevelPhysics2D.PhysicsWorld.WorldProfile-writeTransforms.md) | Time spent writing the body poses to the transform system. |

### Static Methods

| Method | Description |
| --- | --- |
| [Add](LowLevelPhysics2D.PhysicsWorld.WorldProfile.Add.md) | Add the specified world profiles together. |
| [Maximum](LowLevelPhysics2D.PhysicsWorld.WorldProfile.Maximum.md) | Find the maximum values the specified world profiles. |
