---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-isPlaying.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-isPlaying.html"
source_sha256: eb3047082d2dbbd937221137e5ef3c66730acc68e1ec93c1e323d139d94a8f36
---

# [AudioSource](AudioSource.md).isPlaying

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool isPlaying;
```

### Description

Returns whether the AudioSource is currently playing an [AudioResource](Audio.AudioResource.md)(Read Only).

AudioSource.isPlaying returns true if the [AudioSource](AudioSource.md) is playing any [AudioResource](Audio.AudioResource.md), such as [AudioClip](AudioClip.md) or AudioRandomContainer. This includes if you use PlayOneShot() or if you play a video or timeline track through the AudioSource.   
  
**Note:** [AudioSource.isPlaying](AudioSource-isPlaying.md) returns *false* when `AudioSource.Pause()` is called. If you use
`AudioSource.Play()` back again, it returns true.  
  
**Note:** If you use [AudioSource.PlayDelayed](AudioSource.PlayDelayed.md) to play your clip, AudioSource.isPlaying returns true during the delay.

```csharp
// When the audio component has stopped playing, play otherClip.
// Remember to assign an AudioClip in the Inspector.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public AudioClip otherClip;
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void Update()
    {
        if (!audioSource.isPlaying)
        { 
            audioSource.clip = otherClip;
            audioSource.Play();
        }
    }
}
```
