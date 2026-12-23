---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-wetMix1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-wetMix1.html"
source_sha256: a635b270c7c544a5dd24433ff4cef3db4ea6da0f7ead0e08e5b4002977016a61
---

# [AudioChorusFilter](AudioChorusFilter.md).wetMix1

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
public float wetMix1;
```

### Description

Volume of 1st chorus tap. 0.0 to 1.0. Default = 0.5.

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
