---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioMixerGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioMixerGroup.html"
source_sha256: 59b2947069f84f69b33242095b3fe16e60eeab396736c606b2e481e14022218c
---

# AudioMixerGroup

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

Object representing a group in the mixer.

Used to route audio to specific channels in an [AudioMixer](Audio.AudioMixer.md), allowing for grouped processing and effects.  
  
Commonly used for managing different categories of sounds, like music, sound effects (SFX), and dialogue with shared volume controls and audio effect settings.  
  
[AudioMixerGroup](Audio.AudioMixerGroup.md)s can be nested for more complex audio hierarchies. Typically, a root "Master" group is used that contains multiple specific groups like "Music", "SFX" and "Dialogue".

```csharp
using UnityEngine;
using UnityEngine.Audio;

// Example of a class that manages audio in a game
public class AudioManager : MonoBehaviour
{
    // References to the AudioMixer and AudioSources
    public AudioMixer audioMixer;
    public AudioSource musicSource;
    public AudioSource sfxSource;

    // Handles to the AudioMixerGroups
    private AudioMixerGroup musicGroup;
    private AudioMixerGroup sfxGroup;

    private void Start()
    {
        // Find the AudioMixerGroups and set the output of the AudioSources to them
        musicGroup = audioMixer.FindMatchingGroups("Music")[0];
        musicSource.outputAudioMixerGroup = musicGroup;

        sfxGroup = audioMixer.FindMatchingGroups("SFX")[0];
        sfxSource.outputAudioMixerGroup = sfxGroup;

        SetMusicVolume(0.8f);
        SetSFXVolume(1.0f);
    }

    public void SetMusicVolume(float volume)
    {
        // Set the volume of the Music group in the AudioMixer
        // Volume needs to be exposed in the AudioMixer
        audioMixer.SetFloat("MusicVolume", volume);
    }

    public void SetSFXVolume(float volume)
    {
        // Set the volume of the SFX group in the AudioMixer
        // Volume needs to be exposed in the AudioMixer
        audioMixer.SetFloat("SFXVolume", volume);
    }
}
```

**Note:** Create your [AudioMixerGroup](Audio.AudioMixerGroup.md)s in the editor before referencing them in code.  
  
Additional resources: [AudioMixer](Audio.AudioMixer.md), [AudioSource](AudioSource.md), [AudioListener](AudioListener.md).

### Properties

| Property | Description |
| --- | --- |
| [audioMixer](Audio.AudioMixerGroup-audioMixer.md) | Gain access to the AudioMixer that this AudioMixerGroup belongs to (Read Only). |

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
