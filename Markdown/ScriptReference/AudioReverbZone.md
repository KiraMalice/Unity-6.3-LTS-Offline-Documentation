---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioReverbZone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioReverbZone.html"
source_sha256: 1751cfc866978d1cbfd48138bc71e85871b8ecab113833ebc042759a7f658d81
---

# AudioReverbZone

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-AudioReverbZone.md "Go to AudioReverbZone Component in the Manual")

## Declaration

```csharp

```

### Description

Reverb Zones are used when you want to create location based ambient effects in the Scene.

As the Audio Listener moves into a Reverb Zone, the ambient effect associated with the zone is gradually applied.
At the max distance there is no effect and at the min distance the effect is fully applied.
For example you can gradually change your character's footsteps sounds and create the
feeling like you where entering into a cavern, going trough a room,
swimming underwater, etc.  
  
You can always mix reverb zones to have combined effects.
For more info check [Reverb Zones](../Manual/class-AudioReverbZone.md) in the manual.

### Properties

| Property | Description |
| --- | --- |
| [decayHFRatio](AudioReverbZone-decayHFRatio.md) | High-frequency to mid-frequency decay time ratio. |
| [decayTime](AudioReverbZone-decayTime.md) | Reverberation decay time at mid frequencies. |
| [density](AudioReverbZone-density.md) | Value that controls the modal density in the late reverberation decay. |
| [diffusion](AudioReverbZone-diffusion.md) | Value that controls the echo density in the late reverberation decay. |
| [HFReference](AudioReverbZone.HFReference.md) | Reference high frequency (hz). |
| [LFReference](AudioReverbZone.LFReference.md) | Reference low frequency (hz). |
| [maxDistance](AudioReverbZone-maxDistance.md) | The distance from the centerpoint that the reverb will not have any effect. Default = 15.0. |
| [minDistance](AudioReverbZone-minDistance.md) | The distance from the centerpoint that the reverb will have full effect at. Default = 10.0. |
| [reflections](AudioReverbZone-reflections.md) | Early reflections level relative to room effect. |
| [reflectionsDelay](AudioReverbZone-reflectionsDelay.md) | Initial reflection delay time. |
| [reverb](AudioReverbZone-reverb.md) | Late reverberation level relative to room effect. |
| [reverbDelay](AudioReverbZone-reverbDelay.md) | Late reverberation delay time relative to initial reflection. |
| [reverbPreset](AudioReverbZone-reverbPreset.md) | Set/Get reverb preset properties. |
| [room](AudioReverbZone-room.md) | Room effect level (at mid frequencies). |
| [roomHF](AudioReverbZone-roomHF.md) | Relative room effect level at high frequencies. |
| [roomLF](AudioReverbZone-roomLF.md) | Relative room effect level at low frequencies. |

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
