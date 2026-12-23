---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioEchoFilter-delay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioEchoFilter-delay.html"
source_sha256: 7124cbcea6f2b9ee7b58d5e177dc647cdee27102e07a4410236fdcec86635656
---

# [AudioEchoFilter](AudioEchoFilter.md).delay

[Switch to Manual](../Manual/class-AudioEchoFilter.md "Go to AudioEchoFilter Component in the Manual")

## Declaration

```csharp
public float delay;
```

### Description

Echo delay in ms. 10 to 5000. Default = 500.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioEchoFilter))]
public class Example : MonoBehaviour
{
    // Set the delay on the chorus filter to the max working value.

    void Start()
    {
        GetComponent<AudioEchoFilter>().delay = 5000f;
    }
}
```
