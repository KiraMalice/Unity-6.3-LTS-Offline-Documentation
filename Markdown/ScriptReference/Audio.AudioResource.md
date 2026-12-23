---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioResource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioResource.html"
source_sha256: 546bde3a88e8b022ef7aa339fb1291cae5cc6620d6b543baf563060e0d7463d7
---

# AudioResource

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

Represents an audio generator asset that you can play through an [AudioSource](AudioSource.md).

**Note**: Audio generators don’t provide direct access to properties like `length`. However, if your audio generator is an [AudioClip](AudioClip.md), you can access these properties through [AudioSource.clip](AudioSource-clip.md). Other types of resources might not provide direct access to these properties because the resources are dynamic or the values might change every time you play the audio.  
  
Additional resources: [AudioClip](AudioClip.md), AudioRandomContainer.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Audio;

// Play an AudioClip, then an AudioResource, through an AudioSource.
[RequireComponent(typeof(AudioSource))]
public class ExampleClass : MonoBehaviour
{
    public AudioClip m_Clip;
    public AudioResource m_Resource;

    IEnumerator Start()
    {
        AudioSource audioSource = GetComponent<AudioSource>();
        audioSource.resource = m_Clip;
        audioSource.Play();

        yield return new WaitForSeconds(audioSource.clip.length);

        audioSource.resource = m_Resource;
        audioSource.Play();
    }
}
```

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
