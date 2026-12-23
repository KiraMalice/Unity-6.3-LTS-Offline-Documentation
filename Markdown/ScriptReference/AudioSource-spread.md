---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-spread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-spread.html"
source_sha256: e0b2d2612a795a8bdf92d634111a4b697fd9576e562d07e171ba75a23190172d
---

# [AudioSource](AudioSource.md).spread

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public float spread;
```

### Description

Sets the spread angle (in degrees) of a 3d stereo or multichannel sound in speaker space.

0 = all sound channels are located at the same speaker location and is 'mono'. 360 = all subchannels are located at the opposite speaker location to the speaker location that it should be according to 3D position. Default = 0.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // when any AudioSource goes trough this transform, it will set it as 'mono'
    // and will restore the value to 3D effect after exiting
    // Make sure the audio source has a collider.
    void OnTriggerEnter(Collider other)
    {
        AudioSource audio = other.GetComponent<AudioSource>();

        if (audio)
        {
            audio.spread = 0;
        }
    }

    void OnTriggerExit(Collider other)
    {
        AudioSource audio = other.GetComponent<AudioSource>();

        if (audio)
        {
            audio.spread = 360;
        }
    }
}
```
