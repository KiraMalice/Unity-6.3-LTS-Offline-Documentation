---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioReverbFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioReverbFilter.html"
source_sha256: dd697f23e6f2552d63ad4f483a642e7de24ba249889cc6e81b442b7f03d8a606
---

# AudioReverbFilter

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-AudioReverbFilter.md "Go to AudioReverbFilter Component in the Manual")

## Declaration

```csharp

```

### Description

The Audio Reverb Filter takes an Audio Clip and distorts it to create a custom reverb effect.

Additional resources: [Audio Reverb Filter](../Manual/class-AudioReverbFilter.md) information.

### Properties

| Property | Description |
| --- | --- |
| [decayHFRatio](AudioReverbFilter-decayHFRatio.md) | Decay HF Ratio : High-frequency to low-frequency decay time ratio. Ranges from 0.1 to 2.0. Default is 0.5. |
| [decayTime](AudioReverbFilter-decayTime.md) | Reverberation decay time at low-frequencies in seconds. Ranges from 0.1 to 20.0. Default is 1.0. |
| [density](AudioReverbFilter-density.md) | Reverberation density (modal density) in percent. Ranges from 0.0 to 100.0. Default is 100.0. |
| [diffusion](AudioReverbFilter-diffusion.md) | Reverberation diffusion (echo density) in percent. Ranges from 0.0 to 100.0. Default is 100.0. |
| [dryLevel](AudioReverbFilter-dryLevel.md) | Mix level of dry signal in output in millibels (mB). Ranges from -10000.0 to 0.0. Default is 0. |
| [hfReference](AudioReverbFilter-hfReference.md) | Reference high frequency in hertz (Hz). Ranges from 1000.0 to 20000.0. Default is 5000.0. |
| [lfReference](AudioReverbFilter-lfReference.md) | Reference low-frequency in hertz (Hz). Ranges from 20.0 to 1000.0. Default is 250.0. |
| [reflectionsDelay](AudioReverbFilter-reflectionsDelay.md) | Late reverberation level relative to room effect in millibels (mB). Ranges from -10000.0 to 2000.0. Default is 0.0. |
| [reflectionsLevel](AudioReverbFilter-reflectionsLevel.md) | Early reflections level relative to room effect in millibels (mB). Ranges from -10000.0 to 1000.0. Default is -10000.0. |
| [reverbDelay](AudioReverbFilter-reverbDelay.md) | Late reverberation delay time relative to first reflection in seconds. Ranges from 0.0 to 0.1. Default is 0.04. |
| [reverbLevel](AudioReverbFilter-reverbLevel.md) | Late reverberation level relative to room effect in millibels (mB). Ranges from -10000.0 to 2000.0. Default is 0.0. |
| [reverbPreset](AudioReverbFilter-reverbPreset.md) | Set/Get reverb preset properties. |
| [room](AudioReverbFilter-room.md) | Room effect level at low frequencies in millibels (mB). Ranges from -10000.0 to 0.0. Default is 0.0. |
| [roomHF](AudioReverbFilter-roomHF.md) | Room effect high-frequency level re. low frequency level in millibels (mB). Ranges from -10000.0 to 0.0. Default is 0.0. |
| [roomLF](AudioReverbFilter-roomLF.md) | Room effect low-frequency level in millibels (mB). Ranges from -10000.0 to 0.0. Default is 0.0. |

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
