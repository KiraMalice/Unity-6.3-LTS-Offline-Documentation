---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-time.html"
source_sha256: b9fb6492d9d79a1732cc41846e7ab386135ba154f21829fdf2e46423efd6517c
---

# [AudioSource](AudioSource.md).time

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public float time;
```

### Description

Audio source playback position in seconds.

Use this property to read the current playback time or to seek to a new playback time.  
  
If the audio source is **not playing**, [time](AudioSource-time.md) will always return 0, regardless of any previously set or expected playback position.  
If you need to know the playback position when the audio source is not playing, use [timeSamples](AudioSource-timeSamples.md) instead.  
Setting this property while the audio source is not playing will update the playback position, but it will only take effect once playback begins.  
  
**Be aware that:** On a compressed audio track, the reported playback position does not necessarily reflect the exact time in the track.  
Compressed audio is stored in packets, and the size of these packets depends on the compression settings. In many cases, a single packet can represent 2–3 seconds of audio.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Return))
        {
            audioSource.Stop();
            audioSource.Play();
        }
        Debug.Log(audioSource.time);
    }
}
```
