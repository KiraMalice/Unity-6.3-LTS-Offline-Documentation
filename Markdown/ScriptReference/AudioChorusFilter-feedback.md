---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter-feedback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter-feedback.html"
source_sha256: eb489f47ecdb9c922f00b313d46de726ae0922cc67e5738f64d4760103b6c119
---

**Method group is Obsolete**

# [AudioChorusFilter](AudioChorusFilter.md).feedback

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp
Obsolete 

public float feedback;
```

### Description

Chorus feedback. Controls how much of the wet signal gets fed back into the chorus buffer. 0.0 to 1.0. Default = 0.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioChorusFilter))]
public class Example : MonoBehaviour
{
    // Process only once the signal and dont introduce feedback to the filter.
    void Start()
    {
        GetComponent<AudioChorusFilter>().feedback = 0f;
    }
}
```
