---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorldDefinition.html"
source_sha256: b5edd0f297cda757a16d87245ebf7c6026ec29148a30ac30f229ed447eda4fad
---

# PhysicsWorldDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md) definition used to specify important initial properties.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsWorldDefinition-defaultDefinition.md) | Get a default PhysicsWorld definition. |

### Properties

| Property | Description |
| --- | --- |
| [autoBodyUpdateCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-autoBodyUpdateCallbacks.md) | Controls if body update callback targets are automatically called. See PhysicsWorld.SendBodyUpdateCallbacks. |
| [autoContactCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-autoContactCallbacks.md) | Controls if shape contact callback targets are automatically called. See PhysicsWorld.SendContactCallbacks. |
| [autoJointThresholdCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-autoJointThresholdCallbacks.md) | Controls if joint threshold callback targets are automatically called. See PhysicsWorld.SendJointThresholdCallbacks. |
| [autoTriggerCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-autoTriggerCallbacks.md) | Controls if shape trigger callback targets are automatically called. See PhysicsWorld.SendTriggerCallbacks. |
| [bounceThreshold](LowLevelPhysics2D.PhysicsWorldDefinition-bounceThreshold.md) | Adjust the bounce threshold, usually in meters per second. It is recommended not to make this value very small because it will prevent bodies from sleeping. See PhysicsWorld.bounceThreshold. |
| [contactDamping](LowLevelPhysics2D.PhysicsWorldDefinition-contactDamping.md) | The contact bounciness with 1 being critical damping (non-dimensional). See PhysicsWorld.contactDamping. |
| [contactFilterCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-contactFilterCallbacks.md) | Controls if contact filter callbacks will be called. A contact filter callback allows direct control over whether a contact will be created between a pair of shapes. This applies to both triggers and non-triggers but only with Dynamic bodies. These are relatively expensive so disabling them can provide a significant performance benefit. A contact filter callback will call the PhysicsShape.callbackTarget for both shapes involved if they implement IContactFilterCallback. |
| [contactFrequency](LowLevelPhysics2D.PhysicsWorldDefinition-contactFrequency.md) | The contact stiffness, in cycles per second. See PhysicsWorld.contactFrequency. |
| [contactHitEventThreshold](LowLevelPhysics2D.PhysicsWorldDefinition-contactHitEventThreshold.md) | The contact hit event threshold controls the collision speed needed to generate a contact hit event, usually in meters per second. See ContactHitEvent. See PhysicsWorld.contactHitEventThreshold. |
| [contactRecycleDistance](LowLevelPhysics2D.PhysicsWorldDefinition-contactRecycleDistance.md) | The contact recycle distance, in meters. Setting this to zero disables contact point recycling. Contact recycling reuses contact points across simulation time-steps when the relative movement is small. This feature improves stability and performance by around 25% (approximately). Contact points are not recalculated until shapes move more than 5cm (default) relative to each other. Contact recycling skips some updates such as friction, pre-solve (etc) until the contacts are no longer recycled. See PhysicsWorld.contactRecycleDistance. |
| [contactSpeed](LowLevelPhysics2D.PhysicsWorldDefinition-contactSpeed.md) | The contact speed used to solve overlaps, in meters per second. See PhysicsWorld.contactSpeed. |
| [continuousAllowed](LowLevelPhysics2D.PhysicsWorldDefinition-continuousAllowed.md) | Controls if continuous collision detection will be used between Dynamic and Static bodies. Generally you should keep continuous collision enabled to prevent fast moving objects from going through Static objects. The performance gain from disabling continuous collision is minor. See PhysicsWorld.continuousAllowed |
| [drawCapacity](LowLevelPhysics2D.PhysicsWorldDefinition-drawCapacity.md) | Controls the draw capacity. The draw capacity of the buffers when drawing are initially zero however increasing this value will mean buffers won't be resized when more elements are drawn and therefore no GC allocations will occur. Changes won't take effect until exiting play mode. This value directly controls the capacity for each element type drawn. This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawCapacity. |
| [drawColors](LowLevelPhysics2D.PhysicsWorldDefinition-drawColors.md) | Controls what colors are used to draw PhysicsBody, PhysicsShape, PhysicsJoint etc. This is only used in the Unity Editor or in a Development Player. See DrawColors. |
| [drawContactType](LowLevelPhysics2D.PhysicsWorldDefinition-drawContactType.md) | Controls how contact points are drawn. See DrawContactType. |
| [drawFillAlpha](LowLevelPhysics2D.PhysicsWorldDefinition-drawFillAlpha.md) | Controls the draw fill alpha. This is used to scale the interior fill alpha and is only used when PhysicsWorld.DrawFillOptions.Outline is used so that the interior color can be distinguished from the outline color by transparency. This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawFillAlpha. |
| [drawFillOptions](LowLevelPhysics2D.PhysicsWorldDefinition-drawFillOptions.md) | Controls what aspects of is drawn using LowLevelPhysics2D.PhysicsWorld.Draw. This is only used in the Unity Editor or in a Development Player. See DrawFillOptions. |
| [drawImpulseScale](LowLevelPhysics2D.PhysicsWorldDefinition-drawImpulseScale.md) | Controls the joint contact impulse scale used when drawing contact impulses. This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawImpulseScale. |
| [drawNormalScale](LowLevelPhysics2D.PhysicsWorldDefinition-drawNormalScale.md) | Controls the joint contact normal scale used when drawing contact normals. This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawNormalScale. |
| [drawOptions](LowLevelPhysics2D.PhysicsWorldDefinition-drawOptions.md) | Draw Options used to control what is drawn using LowLevelPhysics2D.PhysicsWorld.Draw. This is only used in the Unity Editor or in a Development Player. See DrawOptions. |
| [drawPointScale](LowLevelPhysics2D.PhysicsWorldDefinition-drawPointScale.md) | Controls the draw point scale used when drawing points. This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawPointScale. |
| [drawThickness](LowLevelPhysics2D.PhysicsWorldDefinition-drawThickness.md) | Controls the draw thickness (outline and orientation). This is only used in the Unity Editor or in a Development Player. See PhysicsWorld.drawThickness. |
| [gravity](LowLevelPhysics2D.PhysicsWorldDefinition-gravity.md) | Get/Set the gravity vector applied to all bodies in the world, usually in m/s^2. See PhysicsWorld.gravity. |
| [maximumLinearSpeed](LowLevelPhysics2D.PhysicsWorldDefinition-maximumLinearSpeed.md) | Get/Set the maximum linear speed. See PhysicsWorld.maximumLinearSpeed. |
| [preSolveCallbacks](LowLevelPhysics2D.PhysicsWorldDefinition-preSolveCallbacks.md) | Controls if pre-solve callbacks will be called. This only applies to Dynamic bodies and is ignored for triggers. These are relatively expensive so disabling them can provide a significant performance benefit. A pre-solve callback will call the PhysicsShape.callbackTarget for both shapes involved if they implement IPreSolveCallback. |
| [simulateType](LowLevelPhysics2D.PhysicsWorldDefinition-simulateType.md) | Get/Set the simulation mode which controls when or if the simulation will be automatically simulated. See SimulationType and PhysicsWorld.Simulate. |
| [simulationSubSteps](LowLevelPhysics2D.PhysicsWorldDefinition-simulationSubSteps.md) | Get/Set the simulation sub-steps to use during simulation. See PhysicsWorld.Simulate. See PhysicsWorld.simulationSubSteps. |
| [simulationWorkers](LowLevelPhysics2D.PhysicsWorldDefinition-simulationWorkers.md) | Get/Set the simulation worker count for the world. A single simulation worker is always used for simulation therefore a worker count of one means single thread simulation only. The actual quantity of workers used will always be capped to those available on the current device and reading the property will return the number of workers actually being used by the device. Changing the worker count continuously is not recommend and will impact performance as it requires the task queue be recreated. See PhysicsWorld.simulationWorkers. |
| [sleepingAllowed](LowLevelPhysics2D.PhysicsWorldDefinition-sleepingAllowed.md) | Controls if bodies go to sleep when not moving and not interacting. Sleeping can provide a significant performance improvement when many Dynamic or Kinematic bodies are in the world. See PhysicsWorld.sleepingAllowed |
| [transformPlane](LowLevelPhysics2D.PhysicsWorldDefinition-transformPlane.md) | Controls the transform plane that the world uses when writing transforms. See PhysicsWorld.transformWriteMode. See PhysicsWorld.transformPlane. |
| [transformTweening](LowLevelPhysics2D.PhysicsWorldDefinition-transformTweening.md) | Controls if Transform tweening is used. Transform tweening is where bodies that have their PhysicsBody.transformObject set, write to the UnityEngine.Transform each frame depending on the specific body TransformWriteMode set. Regardless of this setting, Transform tweening is never used if the PhysicsWorld.simulationType set to PhysicsWorld.SimulationType.Update or PhysicsWorld.transformWriteMode is PhysicsWorld.TransformWriteMode.Off. See PhysicsWorld.transformTweening. |
| [transformWriteMode](LowLevelPhysics2D.PhysicsWorldDefinition-transformWriteMode.md) | Controls how transform writing is handled. Only bodies that have their PhysicsBody.transformWriteMode active and produce a BodyUpdateEvent will write to a transform. See TransformWriteMode. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsWorldDefinition](LowLevelPhysics2D.PhysicsWorldDefinition-ctor.md) | Create a default PhysicsWorld definition. |
