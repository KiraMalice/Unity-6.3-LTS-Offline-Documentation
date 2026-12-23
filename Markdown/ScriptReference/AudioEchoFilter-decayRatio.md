---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioEchoFilter-decayRatio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioEchoFilter-decayRatio.html"
source_sha256: 62b4260f698e9e8b34a1636e043b0d364cf167fccb3f8f30502d92cfca8d7b1c
---

# [AudioEchoFilter](AudioEchoFilter.md).decayRatio

[Switch to Manual](../Manual/class-AudioEchoFilter.md "Go to AudioEchoFilter Component in the Manual")

## Declaration

```csharp
public float decayRatio;
```

### Description

Echo decay per delay. 0 to 1. 1.0 = No decay, 0.0 = total decay (i.e. simple 1 line delay). Default = 0.5.

```csharp
using UnityEngine;

[RequireComponent(typeof(AudioSource))]
[RequireComponent(typeof(AudioEchoFilter))]
public class Example : MonoBehaviour
{
    // Set the decayRatio on the chorus filter to total decay

    void Start()
    {
        GetComponent<AudioEchoFilter>().decayRatio = 0.0f;
    }
}
```
