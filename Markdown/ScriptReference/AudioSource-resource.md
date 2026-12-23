---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-resource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-resource.html"
source_sha256: b224851d5dfdb00733e0d2c0abd685b16f7dda10cfb747aa796d5777990b42a2
---

# [AudioSource](AudioSource.md).resource

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public Audio.AudioResource resource;
```

### Description

The default [AudioResource](Audio.AudioResource.md) to play.

You can also use this property to set the [AudioResource](Audio.AudioResource.md) that plays next.  
  
**Note**: Audio generators don’t provide direct access to properties like `length`. However, if your audio generator is an [AudioClip](AudioClip.md), you can access these properties through [AudioSource.clip](AudioSource-clip.md). Other types of resources might not provide direct access to these properties because the resources are dynamic or the values might change every time you play the audio.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
public class ExampleClass : MonoBehaviour
{
    public AudioResource m_Resource;

    public void PlayAudioResource()
    {
        AudioSource audioSource = GetComponent<AudioSource>();
        audioSource.resource = m_Resource;
        audioSource.Play();
    }
}
```
