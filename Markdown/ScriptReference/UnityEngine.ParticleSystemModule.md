---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.ParticleSystemModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.ParticleSystemModule.html"
source_sha256: b1062535638f933faeca94fc22e2a3e6fbefa38d4aa83d8db77c2cad18607398
---

# UnityEngine.ParticleSystemModule

## Declaration

```csharp

```

### Description

The ParticleSystem module implements Unity's Particle System.

### Classes

| Class | Description |
| --- | --- |
| [IJobParticleSystemExtensions](ParticleSystemJobs.IJobParticleSystemExtensions.md) | Extension methods for Jobs using the IJobParticleSystem interface. |
| [IJobParticleSystemParallelForBatchExtensions](ParticleSystemJobs.IJobParticleSystemParallelForBatchExtensions.md) | Extension methods for Jobs using the IJobParticleSystemParallelForBatch interface. |
| [IJobParticleSystemParallelForExtensions](ParticleSystemJobs.IJobParticleSystemParallelForExtensions.md) | Extension methods for Jobs using the IJobParticleSystemParallelFor interface. |
| [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md) | Method extension for Physics in Particle System. |
| [ParticleSystem](ParticleSystem.md) | Script interface for the Built-in Particle System. Unity's powerful and versatile particle system implementation. |
| [ParticleSystemForceField](ParticleSystemForceField.md) | Script interface for Particle System Force Fields. |
| [ParticleSystemRenderer](ParticleSystemRenderer.md) | Use this class to render particles on to the screen. |

### Structs

| Struct | Description |
| --- | --- |
| [ParticleCollisionEvent](ParticleCollisionEvent.md) | Information about a particle collision. |
| [ParticleSystemJobData](ParticleSystemJobs.ParticleSystemJobData.md) | This struct specifies all the per-particle data. |
| [ParticleSystemNativeArray3](ParticleSystemJobs.ParticleSystemNativeArray3.md) | A container to hold x, y, and z-axis data for particles. |
| [ParticleSystemNativeArray4](ParticleSystemJobs.ParticleSystemNativeArray4.md) | A container to hold 4 arrays of data for particles. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [ParticleSystemAnimationMode](ParticleSystemAnimationMode.md) | The animation mode. |
| [ParticleSystemAnimationRowMode](ParticleSystemAnimationRowMode.md) | The mode used for selecting rows of an animation in the Texture Sheet Animation Module. |
| [ParticleSystemAnimationTimeMode](ParticleSystemAnimationTimeMode.md) | Control how animation frames are selected. |
| [ParticleSystemAnimationType](ParticleSystemAnimationType.md) | The animation type. |
| [ParticleSystemBakeMeshOptions](ParticleSystemBakeMeshOptions.md) | Configure how a Particle System is baked into a mesh. |
| [ParticleSystemBakeTextureOptions](ParticleSystemBakeTextureOptions.md) | Configure how a Particle System is baked into a texture. |
| [ParticleSystemColliderQueryMode](ParticleSystemColliderQueryMode.md) | Whether collider information is available when using the [[ParticleSystem::GetTriggerParticles]] method. |
| [ParticleSystemCollisionMode](ParticleSystemCollisionMode.md) | Whether to use 2D or 3D colliders for particle collisions. |
| [ParticleSystemCollisionQuality](ParticleSystemCollisionQuality.md) | Quality of world collisions. Medium and low quality are approximate and may leak particles. |
| [ParticleSystemCollisionType](ParticleSystemCollisionType.md) | The type of collisions to use for a given Particle System. |
| [ParticleSystemCullingMode](ParticleSystemCullingMode.md) | The action to perform when the Particle System is offscreen. |
| [ParticleSystemCurveMode](ParticleSystemCurveMode.md) | The particle curve mode. |
| [ParticleSystemCustomData](ParticleSystemCustomData.md) | Which stream of custom particle data to set. |
| [ParticleSystemCustomDataMode](ParticleSystemCustomDataMode.md) | Which mode CustomDataModule uses to generate its data. |
| [ParticleSystemEmitterVelocityMode](ParticleSystemEmitterVelocityMode.md) | Control how a Particle System calculates its velocity. |
| [ParticleSystemForceFieldShape](ParticleSystemForceFieldShape.md) | The type of shape used for influencing particles in the Force Field Component. |
| [ParticleSystemGameObjectFilter](ParticleSystemGameObjectFilter.md) | The particle GameObject filtering mode that specifies which objects are used by specific Particle System modules. |
| [ParticleSystemGradientMode](ParticleSystemGradientMode.md) | The particle gradient mode. |
| [ParticleSystemGravitySource](ParticleSystemGravitySource.md) | Options for which physics system to use the gravity setting from. |
| [ParticleSystemInheritVelocityMode](ParticleSystemInheritVelocityMode.md) | How to apply emitter velocity to particles. |
| [ParticleSystemMeshDistribution](ParticleSystemMeshDistribution.md) | Sets which method Unity uses to randomly assign Meshes to particles. |
| [ParticleSystemMeshShapeType](ParticleSystemMeshShapeType.md) | The mesh emission type. |
| [ParticleSystemNoiseQuality](ParticleSystemNoiseQuality.md) | The quality of the generated noise. |
| [ParticleSystemOverlapAction](ParticleSystemOverlapAction.md) | What action to perform when the particle trigger module passes a test. |
| [ParticleSystemRenderMode](ParticleSystemRenderMode.md) | The rendering mode for particle systems. |
| [ParticleSystemRenderSpace](ParticleSystemRenderSpace.md) | How particles are aligned when rendered. |
| [ParticleSystemRingBufferMode](ParticleSystemRingBufferMode.md) | Control how particles are removed from the Particle System. |
| [ParticleSystemScalingMode](ParticleSystemScalingMode.md) | Control how particle systems apply transform scale. |
| [ParticleSystemShapeMultiModeValue](ParticleSystemShapeMultiModeValue.md) | The mode used to generate new points in a shape. |
| [ParticleSystemShapeTextureChannel](ParticleSystemShapeTextureChannel.md) | The texture channel. |
| [ParticleSystemShapeType](ParticleSystemShapeType.md) | The emission shape. |
| [ParticleSystemSimulationSpace](ParticleSystemSimulationSpace.md) | Defines the coordinate space in which particles are simulated. |
| [ParticleSystemSortMode](ParticleSystemSortMode.md) | The sorting mode for particle systems. |
| [ParticleSystemStopAction](ParticleSystemStopAction.md) | The action to perform when the Particle System stops. |
| [ParticleSystemStopBehavior](ParticleSystemStopBehavior.md) | The behavior to apply when calling Stop. |
| [ParticleSystemSubEmitterProperties](ParticleSystemSubEmitterProperties.md) | The properties of sub-emitter particles. |
| [ParticleSystemSubEmitterType](ParticleSystemSubEmitterType.md) | The events that cause new particles to be spawned. |
| [ParticleSystemTrailMode](ParticleSystemTrailMode.md) | Choose how Particle Trails are generated. |
| [ParticleSystemTrailTextureMode](ParticleSystemTrailTextureMode.md) | Choose how textures are applied to Particle Trails. |
| [ParticleSystemTriggerEventType](ParticleSystemTriggerEventType.md) | The different types of particle triggers. |
| [ParticleSystemVertexStream](ParticleSystemVertexStream.md) | All possible Particle System vertex shader inputs. |
| [UVChannelFlags](Rendering.UVChannelFlags.md) | A flag representing each UV channel. |
