---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioHighPassFilter-highpassResonanceQ.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioHighPassFilter-highpassResonanceQ.html"
source_sha256: e806d594cb90ae558d656fb8c9d28dfec82d8ebb1ef08aa4c439d6230128f362
---

# [AudioHighPassFilter](AudioHighPassFilter.md).highpassResonanceQ

[Switch to Manual](../Manual/class-AudioHighPassFilter.md "Go to AudioHighPassFilter Component in the Manual")

## Declaration

```csharp
public float highpassResonanceQ;
```

### Description

Determines how much the filter's self-resonance isdampened.

Higher Highpass resonance Q indicates a lower rate of
energy loss i.e. the oscillations die out more slowly.  
  
Highpass resonance Q value goes from 1.0 to 10.0. Default = 1.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioHighPassFilter))]
public class Example : MonoBehaviour
{
    // Moves the Highpass Resonance Quality Factor from 0 to 10 following a Sinus function
    // Attach this to an audio source with a HighPassFilter to listen it working.

    void Update()
    {
        GetComponent<AudioHighPassFilter>().highpassResonanceQ = (Mathf.Sin(Time.time) * 5 + 5);
    }
}
```
