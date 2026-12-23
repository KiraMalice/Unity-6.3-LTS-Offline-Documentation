---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioLowPassFilter-lowpassResonanceQ.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioLowPassFilter-lowpassResonanceQ.html"
source_sha256: 7fd8169435d6d1345a04d2ad585d109b2010d6c7a92de4bbd6075dc61966e117
---

# [AudioLowPassFilter](AudioLowPassFilter.md).lowpassResonanceQ

[Switch to Manual](../Manual/class-AudioLowPassFilter.md "Go to AudioLowPassFilter Component in the Manual")

## Declaration

```csharp
public float lowpassResonanceQ;
```

### Description

Determines how much the filter's self-resonance is dampened.

Higher Lowpass Resonance Q indicates a lower rate of energy loss i.e. the oscillations die out more slowly.  
  
Lowpass resonance Q value goes from 1.0 to 10.0. Default = 1.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioLowPassFilter))]
public class Example : MonoBehaviour
{
    // Moves the Lowpass Resonance Quality Factor from 0 to 10 following a Sinus function
    // Attach this to an audio source with a LowPassFilter to listen to it working.

    void Update()
    {
        GetComponent<AudioLowPassFilter>().lowpassResonanceQ = (Mathf.Sin(Time.time) * 5 + 5);
    }
}
```
