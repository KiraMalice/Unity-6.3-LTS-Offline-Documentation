---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D.html"
source_sha256: 1699a28b3e5cbde9989557c30b9cf88b234c8b98ee27ccd316065798cfdc8e42
---

# PhysicsJobOptions2D

struct in
UnityEngine

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A set of options that control how physics operates when using the job system to multithread the physics simulation.

Multithreaded physics is currently an experimental feature. As such, many options are exposed that allow performance configuration that may not be available when the feature moves out of experimental status.  
  
A physics simulation executes in the following discrete stages:  
  
• Find New Contacts  
• Contact Collision  
• Discrete Solver (Clear Island Flags -> Discrete Island Traversal -> Discrete Island Solver -> Synchronize Fixtures -> Find New Contacts)  
• Continuous Solver (Clear Island Flags > Continuous Island Traversal -> Discrete Island Solver -> Synchronize Fixtures -> Find New Contacts)  
• Clear Body Forces  
• Update Trigger Contacts  
  
These stages execute in the order given above. Each stage is run as a job "task". Each task executes sub job tasks, which are shown in parenthesis above. When executing a job, physics simulation may process bodies, contacts, joints, and so on, across multiple job threads. You can task each of these threads with executing a specific number of items, such as bodies, contacts and joints. Many of the options provided here allow you to control the minimum number of items assigned to each job. Raising the minimum can reduce the number of jobs required. This is because running a lot of jobs, each processing only a few items, is usually not very efficient. The default settings provide a decent performance to job balance, however you are free to experiment.  
  
Additionally, prior to the simulation being run, [Rigidbody2D](Rigidbody2D.md) interpolation/extrapolation poses are stored ready for per-frame interpolation/extrapolation. These are also executed using the job system and are controlled here.

### Properties

| Property | Description |
| --- | --- |
| [clearBodyForcesPerJob](PhysicsJobOptions2D-clearBodyForcesPerJob.md) | Controls the minimum number of bodies to be cleared in each simulation job. |
| [clearFlagsPerJob](PhysicsJobOptions2D-clearFlagsPerJob.md) | Controls the minimum number of flags to be cleared in each simulation job. |
| [collideContactsPerJob](PhysicsJobOptions2D-collideContactsPerJob.md) | Controls the minimum number of contacts to collide in each simulation job. |
| [findNearestContactsPerJob](PhysicsJobOptions2D-findNearestContactsPerJob.md) | Controls the minimum number of nearest contacts to find in each simulation job. |
| [interpolationPosesPerJob](PhysicsJobOptions2D-interpolationPosesPerJob.md) | Controls the minimum number of Rigidbody2D being interpolated in each simulation job. |
| [islandSolverBodiesPerJob](PhysicsJobOptions2D-islandSolverBodiesPerJob.md) | Controls the minimum number of bodies to solve in each simulation job when performing island solving. |
| [islandSolverBodyCostScale](PhysicsJobOptions2D-islandSolverBodyCostScale.md) | Scales the cost of each body during discrete island solving. |
| [islandSolverContactCostScale](PhysicsJobOptions2D-islandSolverContactCostScale.md) | Scales the cost of each contact during discrete island solving. |
| [islandSolverContactsPerJob](PhysicsJobOptions2D-islandSolverContactsPerJob.md) | Controls the minimum number of contacts to solve in each simulation job when performing island solving. |
| [islandSolverCostThreshold](PhysicsJobOptions2D-islandSolverCostThreshold.md) | The minimum threshold cost of all bodies, contacts and joints in an island during discrete island solving. |
| [islandSolverJointCostScale](PhysicsJobOptions2D-islandSolverJointCostScale.md) | Scales the cost of each joint during discrete island solving. |
| [newContactsPerJob](PhysicsJobOptions2D-newContactsPerJob.md) | Controls the minimum number of new contacts to find in each simulation job. |
| [syncContinuousFixturesPerJob](PhysicsJobOptions2D-syncContinuousFixturesPerJob.md) | Controls the minimum number of fixtures to synchronize in the broadphase during continuous island solving in each simulation job. |
| [syncDiscreteFixturesPerJob](PhysicsJobOptions2D-syncDiscreteFixturesPerJob.md) | Controls the minimum number of fixtures to synchronize in the broadphase during discrete island solving in each simulation job. |
| [updateTriggerContactsPerJob](PhysicsJobOptions2D-updateTriggerContactsPerJob.md) | Controls the minimum number of trigger contacts to update in each simulation job. |
| [useConsistencySorting](PhysicsJobOptions2D-useConsistencySorting.md) | Should physics simulation sort multi-threaded results to maintain processing order consistency? |
| [useMultithreading](PhysicsJobOptions2D-useMultithreading.md) | Should physics simulation use multithreading? |
