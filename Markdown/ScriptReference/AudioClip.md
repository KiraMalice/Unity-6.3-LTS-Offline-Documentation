---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClip.html"
source_sha256: 381152e06d002dc7a28888fc2cc430f963d5869ca5c9e6614c380be67299e052
---

# AudioClip

class in
UnityEngine

/

Inherits from:[Audio.AudioResource](Audio.AudioResource.md)

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

  

Implements interfaces:[IAudioGenerator](Audio.IAudioGenerator.md), [ICapabilities](Audio.GeneratorInstance.ICapabilities.md)

[Switch to Manual](../Manual/class-AudioClip.md "Go to AudioClip Component in the Manual")

## Declaration

```csharp

```

### Description

A container for audio data.

An AudioClip stores the audio file either compressed as ogg vorbis or uncompressed.
AudioClips are referenced and used by AudioSources to play sounds.  
  
Additional resources: [AudioClip component](../Manual/class-AudioClip.md) in the Components Reference.

### Properties

| Property | Description |
| --- | --- |
| [ambisonic](AudioClip-ambisonic.md) | Returns true if this audio clip is ambisonic (read-only). |
| [channels](AudioClip-channels.md) | The number of channels in the audio clip. (Read Only) |
| [frequency](AudioClip-frequency.md) | The sample frequency of the clip in Hertz. (Read Only) |
| [length](AudioClip-length.md) | The length of the audio clip in seconds. (Read Only) |
| [loadInBackground](AudioClip-loadInBackground.md) | Enable this property to load the AudioClip asynchronously in the background instead of on the main thread. Set this property in the Inspector (Read Only). |
| [loadState](AudioClip-loadState.md) | Returns the current load state of the audio data associated with an AudioClip. |
| [loadType](AudioClip-loadType.md) | The load type of the clip (read-only). |
| [preloadAudioData](AudioClip-preloadAudioData.md) | Enable this property in the Inspector to preload audio data from the audio clip when loading the clip Asset (Read Only). |
| [samples](AudioClip-samples.md) | The length of the audio clip in samples. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [GetData](AudioClip.GetData.md) | Fills an array with sample data from the audio clip. |
| [LoadAudioData](AudioClip.LoadAudioData.md) | Loads the asset data of an AudioClip into memory, so it will immediately be ready to play. |
| [SetData](AudioClip.SetData.md) | Fills an audio clip with sample data from an array or Span. Overwrites existing data if necessary. |
| [UnloadAudioData](AudioClip.UnloadAudioData.md) | Unloads the audio data associated with the clip. This works only for AudioClips that are based on actual sound file assets. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](AudioClip.Create.md) | Creates a user AudioClip with a name and with the given length in samples, channels and frequency. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PCMReaderCallback](AudioClip.PCMReaderCallback.md) | Unity calls this delegate each time AudioClip reads data. |
| [PCMSetPositionCallback](AudioClip.PCMSetPositionCallback.md) | Unity calls this delegate each time AudioClip changes read position. |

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
