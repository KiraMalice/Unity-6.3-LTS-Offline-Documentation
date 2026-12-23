---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.PlayOneShot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.PlayOneShot.html"
source_sha256: 112ebcb7a21479cfed47e548598beaef322b2219e608220782a26215a99fef56
---

# [AudioSource](AudioSource.md).PlayOneShot

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void PlayOneShot(AudioClip clip,
float volumeScale = 1.0F);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The clip being played. |
| volumeScale | The scale of the volume. Unity automatically clamps negative scales to zero. Note: Scales larger than one might cause clipping. |

### Description

Plays an [AudioClip](AudioClip.md), and scales the [AudioSource](AudioSource.md) volume by volumeScale.

[AudioSource.PlayOneShot](AudioSource.PlayOneShot.md) does not cancel clips that are already being played by [AudioSource.PlayOneShot](AudioSource.PlayOneShot.md) and [AudioSource.Play](AudioSource.Play.md). For more information on how this method differs from [AudioSource.Play](AudioSource.Play.md), see [AudioSource](AudioSource.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(AudioSource))]
public class ExampleClass : MonoBehaviour
{
    public AudioClip impact;
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
    }

    void OnCollisionEnter()
    {
        audioSource.PlayOneShot(impact, 0.7F);
    }
}
```

Additional resources: [AudioSource.Play](AudioSource.Play.md).
