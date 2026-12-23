---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-timeSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-timeSamples.html"
source_sha256: 8885325d481cc4f6cce908ffc216ba2d9a4a08475363c4665f8120fe3b63f4f5
---

# [AudioSource](AudioSource.md).timeSamples

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public int timeSamples;
```

### Description

The current playback position of the AudioSource in PCM samples.

Use this to read current playback time or to seek to a new playback time in samples,
if you want more precise timing than what [time](AudioSource-time.md) variable allows.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(AudioSource))]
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
        Debug.Log(audioSource.timeSamples);
    }
}
```
