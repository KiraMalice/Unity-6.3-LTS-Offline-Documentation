---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-rate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-rate.html"
source_sha256: c90148de82b0c65ba32ec46ad57b64289b4981ea66e9354967a05582fe7b1ed8
---

# [AudioChorusFilter](AudioChorusFilter.md).rate

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float rate;
```

### Description

Chorus modulation rate in hz. 0.0 to 20.0. Default = 0.8 hz.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioChorusFilter))]
public class Example : MonoBehaviour
{
    // Set the rate on the chorus filter to 15hz.
    void Start()
    {
        GetComponent<AudioChorusFilter>().rate = 15;
    }
}
```
