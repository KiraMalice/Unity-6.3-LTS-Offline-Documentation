---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioEchoFilter-dryMix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioEchoFilter-dryMix.html"
source_sha256: 7adae6d7d1f9e15b6df407b6f33eae0f6009de1060fa9c7e80187301c96d7124
---

# [AudioEchoFilter](AudioEchoFilter.md).dryMix

[Switch to Manual](../Manual/class-AudioEchoFilter.md "Go to AudioEchoFilter Component in the Manual")

## Declaration

```csharp
public float dryMix;
```

### Description

Volume of original signal to pass to output. 0.0 to 1.0. Default = 1.0.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioEchoFilter))]
public class Example : MonoBehaviour
{
    // Listen to only Echo (not the original audio source)
    // Set the wet mix to 0 and you will disable the echo.

    void Start()
    {
        GetComponent<AudioEchoFilter>().wetMix = 1.0f;
        GetComponent<AudioEchoFilter>().dryMix = 0.0f;
    }
}
```
