---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioEchoFilter-wetMix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioEchoFilter-wetMix.html"
source_sha256: d9fe6a609214193b725b0f1241b0c1894a2247a79d855b0f11735aea0946df56
---

# [AudioEchoFilter](AudioEchoFilter.md).wetMix

[Switch to Manual](../Manual/class-AudioEchoFilter.md "Go to AudioEchoFilter Component in the Manual")

## Declaration

```csharp
public float wetMix;
```

### Description

Volume of echo signal to pass to output. 0.0 to 1.0. Default = 1.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioEchoFilter))]
public class Example : MonoBehaviour
{
    // Mixes both Echo generated sound and the original audio source
    // if you set the wetMix to 0 you will not have Echo sounds.

    void Start()
    {
        GetComponent<AudioEchoFilter>().wetMix = 1.0f;
        GetComponent<AudioEchoFilter>().dryMix = 1.0f;
    }
}
```
