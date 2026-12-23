---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-dryMix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-dryMix.html"
source_sha256: 6fa1a905a47a00b88504d8d713f9b01edf1a38d64a2bcbda3e6f62241d637383
---

# [AudioChorusFilter](AudioChorusFilter.md).dryMix

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float dryMix;
```

### Description

Volume of original signal to pass to output. 0.0 to 1.0. Default = 0.5.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioChorusFilter))]
public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<AudioChorusFilter>().dryMix = 0f;
    }
}
```
