---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-wetMix2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-wetMix2.html"
source_sha256: 2809d612b00ff5fb66bdab42fa6a81da7b38c6edbbecd8e978ee0988b03f41db
---

# [AudioChorusFilter](AudioChorusFilter.md).wetMix2

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float wetMix2;
```

### Description

Volume of 2nd chorus tap. This tap is 90 degrees out of phase of the first tap. 0.0 to 1.0. Default = 0.5.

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
