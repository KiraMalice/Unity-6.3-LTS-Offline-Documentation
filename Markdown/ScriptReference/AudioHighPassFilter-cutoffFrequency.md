---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioHighPassFilter-cutoffFrequency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioHighPassFilter-cutoffFrequency.html"
source_sha256: 7e4479bb4fce04231436ed38e0be2b802973362ea89fc2aa99eb3f256b157c6e
---

# [AudioHighPassFilter](AudioHighPassFilter.md).cutoffFrequency

[Switch to Manual](../Manual/class-AudioHighPassFilter.md "Go to AudioHighPassFilter Component in the Manual")

## Declaration

```csharp
public float cutoffFrequency;
```

### Description

Highpass cutoff frequency in hz. 10.0 to 22000.0. Default = 5000.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioHighPassFilter))]
public class Example : MonoBehaviour
{
    // Moves the cuttoutFrequency from 10 to 22000 following a Sinus function
    // Attach this to an audio source with a HighPassFilter to listen it working.

    void Update()
    {
        GetComponent<AudioHighPassFilter>().cutoffFrequency = (Mathf.Sin(Time.time) * 11010 + 11000);
    }
}
```
