---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-mute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-mute.html"
source_sha256: 7c43ec40d96d7b8c4cb24e4f9ebe3a4a3aa8b58cd8e9ebfcc8e03f02ef94720b
---

# [AudioSource](AudioSource.md).mute

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool mute;
```

### Description

Un- / Mutes the AudioSource. Mute sets the volume=0, Un-Mute restore the original volume.

```csharp
// Mutes-Unmutes the sound from this object each time the user presses space.
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
            audioSource.mute = !audioSource.mute;
    }
}
```
