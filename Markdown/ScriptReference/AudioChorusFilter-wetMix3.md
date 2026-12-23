---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-wetMix3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-wetMix3.html"
source_sha256: d047681f2a471460c73d705b5e1e4a8c1b45e8a58b5a609ed9fd5ce6dda415bd
---

# [AudioChorusFilter](AudioChorusFilter.md).wetMix3

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float wetMix3;
```

### Description

Volume of 3rd chorus tap. This tap is 90 degrees out of phase of the second tap. 0.0 to 1.0. Default = 0.5.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioChorusFilter))]
public class Example : MonoBehaviour
{
    // Produce random mixes with the Chorus filter.

    AudioChorusFilter filter;

    void Start()
    {
        filter = GetComponent<AudioChorusFilter>();
    }

    void Update()
    {
        filter.wetMix1 = Mathf.Sin(Time.time) * 0.5f + 0.5f;
        filter.wetMix2 = Mathf.Cos(Time.time) * 0.5f + 0.5f;
        filter.wetMix3 = Random.Range(0.0f, 1.0f);
    }
}
```
