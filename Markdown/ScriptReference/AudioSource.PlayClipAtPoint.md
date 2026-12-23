---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.PlayClipAtPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.PlayClipAtPoint.html"
source_sha256: 59eafc41b6daa90e3b3d81ce8c88618b14549a3eea47bdcb65abf27c013a7067
---

# [AudioSource](AudioSource.md).PlayClipAtPoint

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public static void PlayClipAtPoint(AudioClip clip,
Vector3 position,
float volume = 1.0F);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | Audio data to play. |
| position | Position in world space from which sound originates. |
| volume | Playback volume (range from 0.0 - 1.0). |

### Description

Plays an AudioClip at a given position in world space.

This function creates an audio source but automatically disposes of it once the clip has finished playing.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public AudioClip clip; //make sure you assign an actual clip here in the inspector

    void Start()
    {
        AudioSource.PlayClipAtPoint(clip, new Vector3(5, 1, 2));
    }
}
```
