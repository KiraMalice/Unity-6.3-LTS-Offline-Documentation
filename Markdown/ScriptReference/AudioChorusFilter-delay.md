---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-delay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-delay.html"
source_sha256: 52bc6d22dc39e7dccb70768585eadf07d369a9ee96afd0a3274f5e6acbf2c14a
---

# [AudioChorusFilter](AudioChorusFilter.md).delay

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float delay;
```

### Description

Chorus delay in ms. 0.1 to 100.0. Default = 40.0 ms.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioChorusFilter))]
public class Example : MonoBehaviour
{
    // Dont use delay on the filter.
    void Start()
    {
        GetComponent<AudioChorusFilter>().delay = 0.1f;
    }
}
```
