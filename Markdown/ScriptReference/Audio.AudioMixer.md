---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixer.html"
source_sha256: a31583b80743ba66e516cd4848b924b94a1738474ea666163ed7567be17b02a9
---

# AudioMixer

class in
UnityEngine.Audio

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

AudioMixer asset.

This is a singleton representing a specific audio mixer asset in the project.

### Properties

| Property | Description |
| --- | --- |
| [outputAudioMixerGroup](Audio.AudioMixer-outputAudioMixerGroup.md) | Routing target. |
| [updateMode](Audio.AudioMixer-updateMode.md) | How time should progress for this AudioMixer. Used during Snapshot transitions. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearFloat](Audio.AudioMixer.ClearFloat.md) | Resets an exposed parameter to its initial value. |
| [FindMatchingGroups](Audio.AudioMixer.FindMatchingGroups.md) | Returns mixer groups whose path contains the specified substring. |
| [FindSnapshot](Audio.AudioMixer.FindSnapshot.md) | The name must be an exact match. |
| [GetFloat](Audio.AudioMixer.GetFloat.md) | Returns the value of the exposed parameter specified. If the parameter doesn't exist the function returns false. Prior to calling SetFloat and after ClearFloat has been called on this parameter the value returned will be that of the current snapshot or snapshot transition. |
| [SetFloat](Audio.AudioMixer.SetFloat.md) | AudioMixer.SetFloat sets the value of the exposed parameter specified. Once you call this function, mixer snapshots will no longer control the exposed parameter, and you can only modify the parameter using AudioMixer.SetFloat. |
| [TransitionToSnapshots](Audio.AudioMixer.TransitionToSnapshots.md) | Transitions to a weighted mixture of the snapshots specified. This can be used for games that specify the game state as a continuum between states or for interpolating snapshots from a triangulated map location. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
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
