---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.html"
source_sha256: f4e53e434d38982a7502bed22ea5bdd85c50fddb0d98afc4b3968b583d3a89a6
---

# ParticleSystem

class in
UnityEngine

/

Inherits from:[Component](Component.md)

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the Built-in Particle System. Unity's powerful and versatile particle system implementation.

**General parameters**
  
  
The Particle System's general parameters are kept inside a special Main module. These parameters are visible in the Inspector above all the other modules.  
  
In script, these parameters are accessible through [ParticleSystem.main](ParticleSystem-main.md).  
  
**Accessing module properties**  
  
Particle System properties are grouped by the module they belong to, such as [ParticleSystem.noise](ParticleSystem-noise.md) and [ParticleSystem.emission](ParticleSystem-emission.md). These properties are structs, but do not behave like normal C# structs. They are simply interfaces directly into the native code, so it is important to know how to use them, compared to a normal C# struct.  
  
The key difference is that it is not necessary to assign the struct back to the Particle System component. When you set any property on a module struct, Unity immediately assigns that value to the Particle System.  
  
Also, because each module is a struct, you must cache it in a local variable before you can assign any new values to the module. For example, instead of:  
`ParticleSystem.emission.enabled = true; // Doesn't compile`  
write:  
`var emission = ParticleSystem.emission; // Stores the module in a local variable`  
`emission.enabled = true; // Applies the new value directly to the Particle System`  
  
  
**Module effect multipliers**  
  
Every module has special multiplier properties that allow you to change the overall effect of a curve without having to edit the curve itself. These multiplier properties are all named after the curve they affect - for instance ParticleSystem.emission.rateMultiplier controls the overall effect of ParticleSystem.emission.rate in a given system.  
  
**Constant value shorthand**  
  
Parameters support a shorthand notation for simple constant values. To set a constant value for a parameter, all you need to do is assign a number to it. It is not necessary to create a [MinMaxCurve](ParticleSystem.MinMaxCurve.md) or [MinMaxGradient](ParticleSystem.MinMaxGradient.md) object in the [ParticleSystemCurveMode.Constant](ParticleSystemCurveMode.Constant.md) mode.  
  
For example, instead of:  
`var emission = ParticleSystem.emission;`  
`emission.rate = new ParticleSystem.MinMaxCurve(5.0f);`  
write:  
`var emission = ParticleSystem.emission;`  
`emission.rate = 5.0f;`  
  
**Performance note**: When setting properties on particle modules, the settings are passed immediately into native code. This gives the best performance. This means that setting properties on a module struct doesn't set something in script that requires setting back to the Particle System; it all happens automatically.  
  
Additional resources: [Particle](ParticleSystem.Particle.md).

### Properties

| Property | Description |
| --- | --- |
| [collision](ParticleSystem-collision.md) | Script interface for the CollisionModule of a Particle System. |
| [colorBySpeed](ParticleSystem-colorBySpeed.md) | Script interface for the ColorByLifetimeModule of a Particle System. |
| [colorOverLifetime](ParticleSystem-colorOverLifetime.md) | Script interface for the ColorOverLifetimeModule of a Particle System. |
| [customData](ParticleSystem-customData.md) | Script interface for the CustomDataModule of a Particle System. |
| [emission](ParticleSystem-emission.md) | Script interface for the EmissionModule of a Particle System. |
| [externalForces](ParticleSystem-externalForces.md) | Script interface for the ExternalForcesModule of a Particle System. |
| [forceOverLifetime](ParticleSystem-forceOverLifetime.md) | Script interface for the ForceOverLifetimeModule of a Particle System. |
| [has3DParticleRotations](ParticleSystem-has3DParticleRotations.md) | Determines whether the Particle System rotates its particles around only the Z axis, or whether the system specifies separate values for the X, Y and Z axes. |
| [hasNonUniformParticleSizes](ParticleSystem-hasNonUniformParticleSizes.md) | Determines whether the Particle System uses a single value for the width and height (and depth, when using meshes), or if the system specifies different values for each axis. |
| [inheritVelocity](ParticleSystem-inheritVelocity.md) | Script interface for the InheritVelocityModule of a Particle System. |
| [isEmitting](ParticleSystem-isEmitting.md) | Determines whether the Particle System is emitting particles. A Particle System may stop emitting when its emission module has finished, it has been paused or if the system has been stopped using Stop with the StopEmitting flag. Resume emitting by calling Play. |
| [isPaused](ParticleSystem-isPaused.md) | Determines whether the Particle System is paused. |
| [isPlaying](ParticleSystem-isPlaying.md) | Determines whether the Particle System is playing. |
| [isStopped](ParticleSystem-isStopped.md) | Determines whether the Particle System is in the stopped state. |
| [lifetimeByEmitterSpeed](ParticleSystem-lifetimeByEmitterSpeed.md) | Script interface for the Particle System Lifetime By Emitter Speed module. |
| [lights](ParticleSystem-lights.md) | Script interface for the LightsModule of a Particle System. |
| [limitVelocityOverLifetime](ParticleSystem-limitVelocityOverLifetime.md) | Script interface for the LimitVelocityOverLifetimeModule of a Particle System. . |
| [main](ParticleSystem-main.md) | Access the main Particle System settings. |
| [noise](ParticleSystem-noise.md) | Script interface for the NoiseModule of a Particle System. |
| [particleCount](ParticleSystem-particleCount.md) | The current number of particles (Read Only). The number doesn't include particles of child Particle Systems |
| [proceduralSimulationSupported](ParticleSystem-proceduralSimulationSupported.md) | Determines whether this system supports Procedural Simulation. |
| [randomSeed](ParticleSystem-randomSeed.md) | Override the random seed used for the Particle System emission. |
| [rotationBySpeed](ParticleSystem-rotationBySpeed.md) | Script interface for the RotationBySpeedModule of a Particle System. |
| [rotationOverLifetime](ParticleSystem-rotationOverLifetime.md) | Script interface for the RotationOverLifetimeModule of a Particle System. |
| [shape](ParticleSystem-shape.md) | Script interface for the ShapeModule of a Particle System. |
| [sizeBySpeed](ParticleSystem-sizeBySpeed.md) | Script interface for the SizeBySpeedModule of a Particle System. |
| [sizeOverLifetime](ParticleSystem-sizeOverLifetime.md) | Script interface for the SizeOverLifetimeModule of a Particle System. |
| [subEmitters](ParticleSystem-subEmitters.md) | Script interface for the SubEmittersModule of a Particle System. |
| [textureSheetAnimation](ParticleSystem-textureSheetAnimation.md) | Script interface for the TextureSheetAnimationModule of a Particle System. |
| [time](ParticleSystem-time.md) | Playback position in seconds. |
| [totalTime](ParticleSystem-totalTime.md) | Total playback time in seconds, including the Start Delay setting. |
| [trails](ParticleSystem-trails.md) | Script interface for the TrailsModule of a Particle System. |
| [trigger](ParticleSystem-trigger.md) | Script interface for the TriggerModule of a Particle System. |
| [useAutoRandomSeed](ParticleSystem-useAutoRandomSeed.md) | Controls whether the Particle System uses an automatically-generated random number to seed the random number generator. |
| [velocityOverLifetime](ParticleSystem-velocityOverLifetime.md) | Script interface for the VelocityOverLifetimeModule of a Particle System. |

### Public Methods

| Method | Description |
| --- | --- |
| [AllocateAxisOfRotationAttribute](ParticleSystem.AllocateAxisOfRotationAttribute.md) | Ensures that the axisOfRotations particle attribute array is allocated. |
| [AllocateCustomDataAttribute](ParticleSystem.AllocateCustomDataAttribute.md) | Ensures that the customData1 and customData2 particle attribute arrays are allocated. |
| [AllocateMeshIndexAttribute](ParticleSystem.AllocateMeshIndexAttribute.md) | Ensures that the meshIndices particle attribute array is allocated. |
| [Clear](ParticleSystem.Clear.md) | Remove all particles in the Particle System. |
| [Emit](ParticleSystem.Emit.md) | Emit count particles immediately. |
| [GetCustomParticleData](ParticleSystem.GetCustomParticleData.md) | Get a stream of custom per-particle data. |
| [GetParticles](ParticleSystem.GetParticles.md) | Gets the particles of this Particle System. |
| [GetPlaybackState](ParticleSystem.GetPlaybackState.md) | Returns all the data that relates to the current internal state of the Particle System. |
| [GetTrails](ParticleSystem.GetTrails.md) | Returns all the data relating to the current internal state of the Particle System Trails. |
| [IsAlive](ParticleSystem.IsAlive.md) | Does the Particle System contain any live particles, or will it produce more? |
| [Pause](ParticleSystem.Pause.md) | Pauses the system so no new particles are emitted and the existing particles are not updated. |
| [Play](ParticleSystem.Play.md) | Starts the Particle System and resets its playback time to 0. |
| [SetCustomParticleData](ParticleSystem.SetCustomParticleData.md) | Set a stream of custom per-particle data. |
| [SetParticles](ParticleSystem.SetParticles.md) | Sets the particles of this Particle System. |
| [SetParticlesAndTrails](ParticleSystem.SetParticlesAndTrails.md) | Sets the particles and the trails of this Particle System. |
| [SetPlaybackState](ParticleSystem.SetPlaybackState.md) | Use this method with the results of an earlier call to ParticleSystem.GetPlaybackState, in order to restore the Particle System to the state stored in the playbackState object. |
| [Simulate](ParticleSystem.Simulate.md) | Fast-forwards the Particle System by simulating particles over the given period of time, then pauses it. |
| [Stop](ParticleSystem.Stop.md) | Stops playing the Particle System using the supplied stop behaviour. |
| [TriggerSubEmitter](ParticleSystem.TriggerSubEmitter.md) | Triggers the specified sub emitter on all particles of the Particle System. |

### Static Methods

| Method | Description |
| --- | --- |
| [ResetPreMappedBufferMemory](ParticleSystem.ResetPreMappedBufferMemory.md) | Reset the cache of reserved graphics memory used for efficient rendering of Particle Systems. |
| [SetMaximumPreMappedBufferCounts](ParticleSystem.SetMaximumPreMappedBufferCounts.md) | Limits the amount of graphics memory Unity reserves for efficient rendering of Particle Systems. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
