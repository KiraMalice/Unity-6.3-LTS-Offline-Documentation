---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.html"
source_sha256: 95daa5d2678405b88981aa1e896d59b99be1880c12309787a8080c6bf588d888
---

# VisualEffect

class in
UnityEngine.VFX

/

Inherits from:[Behaviour](Behaviour.md)

## Declaration

```csharp

```

### Description

The visual effect class that references an [VisualEffectAsset](VFX.VisualEffectAsset.md) instance within the Scene.

### Properties

| Property | Description |
| --- | --- |
| [aliveParticleCount](VFX.VisualEffect-aliveParticleCount.md) | Returns the sum of all alive particles within the visual effect. |
| [culled](VFX.VisualEffect-culled.md) | Use this property to determine if this visual effect is not visible from any Camera. (Read Only) |
| [initialEventID](VFX.VisualEffect-initialEventID.md) | The default event name ID. To retrieve this value, use the Shader.PropertyID after VisualEffect has awakened or after you've invoked VisualEffect.Reinit. |
| [initialEventName](VFX.VisualEffect-initialEventName.md) | The default event name. Unity calls this event when the VisualEffect awakes, or when you call VisualEffect.Reinit. |
| [outputEventReceived](VFX.VisualEffect-outputEventReceived.md) | Output event are reported trough this callback. |
| [pause](VFX.VisualEffect-pause.md) | Use this property to set the pause state of the visual effect. |
| [playRate](VFX.VisualEffect-playRate.md) | A multiplier that Unity applies to the delta time when it updates the VisualEffect. The default value is 1.0f. |
| [resetSeedOnPlay](VFX.VisualEffect-resetSeedOnPlay.md) | This property controls whether the visual effect generates a new seed for the random number generator with each call to VisualEffect.Play function. |
| [startSeed](VFX.VisualEffect-startSeed.md) | The initial seed used for internal random number generator. |
| [visualEffectAsset](VFX.VisualEffect-visualEffectAsset.md) | The VisualEffectAsset that the VisualEffect uses. |

### Constructors

| Constructor | Description |
| --- | --- |
| [VisualEffect](VFX.VisualEffect-ctor.md) | The VisualEffect constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AdvanceOneFrame](VFX.VisualEffect.AdvanceOneFrame.md) | If VisualEffect.pause is true, this method processes the next visual effect update for exactly one frame with the current delta time. |
| [CreateVFXEventAttribute](VFX.VisualEffect.CreateVFXEventAttribute.md) | Use this method to create a new VFXEventAttribute. |
| [GetAnimationCurve](VFX.VisualEffect.GetAnimationCurve.md) | Gets the value of a named Animation Curve property. |
| [GetBool](VFX.VisualEffect.GetBool.md) | Gets the value of a named bool property. |
| [GetFloat](VFX.VisualEffect.GetFloat.md) | Gets the value of a named float property. |
| [GetGradient](VFX.VisualEffect.GetGradient.md) | Gets the value of a named Gradient property. |
| [GetInt](VFX.VisualEffect.GetInt.md) | Get a named exposed integer. |
| [GetMatrix4x4](VFX.VisualEffect.GetMatrix4x4.md) | Gets the value of a named Matrix4x4 property. |
| [GetMesh](VFX.VisualEffect.GetMesh.md) | Gets the value of a named Mesh property. |
| [GetOutputEventNames](VFX.VisualEffect.GetOutputEventNames.md) | Gets the name of every output event system. |
| [GetParticleSystemInfo](VFX.VisualEffect.GetParticleSystemInfo.md) | Gets information on a particle system. |
| [GetParticleSystemNames](VFX.VisualEffect.GetParticleSystemNames.md) | Gets the name of every particle system. |
| [GetSkinnedMeshRenderer](VFX.VisualEffect.GetSkinnedMeshRenderer.md) | Gets the value of a named Skinned Mesh Renderer property. |
| [GetSpawnSystemInfo](VFX.VisualEffect.GetSpawnSystemInfo.md) | Gets state on a spawn system. |
| [GetSpawnSystemNames](VFX.VisualEffect.GetSpawnSystemNames.md) | Gets the name of every spawn system. |
| [GetSystemNames](VFX.VisualEffect.GetSystemNames.md) | Gets the name of every system. |
| [GetTexture](VFX.VisualEffect.GetTexture.md) | Gets the value of a named texture property. |
| [GetTextureDimension](VFX.VisualEffect.GetTextureDimension.md) | Gets expected texture dimension for a named exposed texture. |
| [GetUInt](VFX.VisualEffect.GetUInt.md) | Gets the value of a named unsigned integer property. |
| [GetVector2](VFX.VisualEffect.GetVector2.md) | Gets the value of a named Vector2 property. |
| [GetVector3](VFX.VisualEffect.GetVector3.md) | Gets the value of a named Vector3 property. |
| [GetVector4](VFX.VisualEffect.GetVector4.md) | Gets the value of a named Vector4 or Color property. |
| [HasAnimationCurve](VFX.VisualEffect.HasAnimationCurve.md) | Checks if the Visual Effect can override an Animation Curve with the name you pass in. |
| [HasAnySystemAwake](VFX.VisualEffect.HasAnySystemAwake.md) | Checks if any particle system in the effect is awake. |
| [HasBool](VFX.VisualEffect.HasBool.md) | Checks if the Visual Effect can override a bool with the name you pass in. |
| [HasFloat](VFX.VisualEffect.HasFloat.md) | Checks if the Visual Effect can override a float with the name you pass in. |
| [HasGradient](VFX.VisualEffect.HasGradient.md) | Checks if the Visual Effect can override a Gradient with the name you pass in. |
| [HasGraphicsBuffer](VFX.VisualEffect.HasGraphicsBuffer.md) | Checks if the Visual Effect can override a GraphicsBuffer with the name you pass in. |
| [HasInt](VFX.VisualEffect.HasInt.md) | Checks if the Visual Effect can override an integer with the name you pass in. |
| [HasMatrix4x4](VFX.VisualEffect.HasMatrix4x4.md) | Checks if the Visual Effect can override a Matrix4x4 with the name you pass in. |
| [HasMesh](VFX.VisualEffect.HasMesh.md) | Checks if the Visual Effect can override a Mesh with the name you pass in. |
| [HasSkinnedMeshRenderer](VFX.VisualEffect.HasSkinnedMeshRenderer.md) | Checks if the Visual Effect can override a Skinned Mesh Renderer with the name you pass in. |
| [HasSystem](VFX.VisualEffect.HasSystem.md) | Use this function to determine if the VisualEffect has the system you pass in. |
| [HasTexture](VFX.VisualEffect.HasTexture.md) | Checks if the Visual Effect can override a texture with the name you pass in. |
| [HasUInt](VFX.VisualEffect.HasUInt.md) | Checks if the Visual Effect can override an unsigned integer with the name you pass in. |
| [HasVector2](VFX.VisualEffect.HasVector2.md) | Checks if the Visual Effect can override a Vector2 with the name you pass in. |
| [HasVector3](VFX.VisualEffect.HasVector3.md) | Checks if the Visual Effect can override a Vector3 with the name you pass in. |
| [HasVector4](VFX.VisualEffect.HasVector4.md) | Checks if the Visual Effect can override a Vector4 or Color with the name you pass in. |
| [Play](VFX.VisualEffect.Play.md) | Use this method to send a play event to every Spawn system. |
| [Reinit](VFX.VisualEffect.Reinit.md) | Reintialize visual effect. |
| [ResetOverride](VFX.VisualEffect.ResetOverride.md) | Use this method to set the overridden state to false. This restores the default value that the Visual Effect Asset specifies. |
| [SendEvent](VFX.VisualEffect.SendEvent.md) | Use this method to send a custom named event. |
| [SetAnimationCurve](VFX.VisualEffect.SetAnimationCurve.md) | Sets the value of a named Animation Curve property. |
| [SetBool](VFX.VisualEffect.SetBool.md) | Sets the value of a named bool property. |
| [SetFloat](VFX.VisualEffect.SetFloat.md) | Sets the value of a float property exposed in the blackboard. |
| [SetGradient](VFX.VisualEffect.SetGradient.md) | Sets the value of a named Gradient property. |
| [SetGraphicsBuffer](VFX.VisualEffect.SetGraphicsBuffer.md) | Sets the value of a named GraphicsBuffer property. |
| [SetInt](VFX.VisualEffect.SetInt.md) | Sets the value of a named integer property. |
| [SetMatrix4x4](VFX.VisualEffect.SetMatrix4x4.md) | Sets the value of a named Matrix4x4 property. |
| [SetMesh](VFX.VisualEffect.SetMesh.md) | Sets the value of a named Mesh property. |
| [SetSkinnedMeshRenderer](VFX.VisualEffect.SetSkinnedMeshRenderer.md) | Sets the value of a named Skinned Mesh Renderer property. |
| [SetTexture](VFX.VisualEffect.SetTexture.md) | Sets the value of a named texture property. |
| [SetUInt](VFX.VisualEffect.SetUInt.md) | Sets the value of a named unsigned integer property. |
| [SetVector2](VFX.VisualEffect.SetVector2.md) | Sets the value of a named Vector2 property. |
| [SetVector3](VFX.VisualEffect.SetVector3.md) | Sets the value of a named Vector3 property. |
| [SetVector4](VFX.VisualEffect.SetVector4.md) | Sets the value of a named Vector4 or Color property. |
| [Simulate](VFX.VisualEffect.Simulate.md) | Use this method to fast-forward the visual effect by simulating all systems for several step counts using the specified delta time. |
| [Stop](VFX.VisualEffect.Stop.md) | Use this method to send a stop event to all Spawn systems. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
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
