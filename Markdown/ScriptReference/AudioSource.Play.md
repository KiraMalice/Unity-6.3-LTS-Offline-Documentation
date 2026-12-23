---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.Play.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.Play.html"
source_sha256: e300bcfc8e3a9c988ca2caccc5ef2395ffd774147ee019e6645e96f87251085c
---

# [AudioSource](AudioSource.md).Play

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void Play(ulong delay = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| delay | Deprecated. Delay in number of samples, assuming a 44100Hz sample rate (meaning that Play(44100) will delay the playing by exactly 1 sec). |

### Description

Plays the [clip](AudioSource-clip.md).

The delay parameter is deprecated, please use the newer [AudioSource.PlayDelayed](AudioSource.PlayDelayed.md) function instead which specifies the delay in seconds.  
  
 If [AudioSource.clip](AudioSource-clip.md) is set to the same clip that is playing then
the clip will sound like it is re-started. [AudioSource](AudioSource.md) will assume
any [Play](AudioSource.Play.md) call will have a new audio clip to play.  
  
**Note:** The [AudioSource.PlayScheduled](AudioSource.PlayScheduled.md) API will give you more accurate control over when the audio clip is played.  
  
For a list of audio file types Unity supports, refer to [Audio Clip](../Manual/class-AudioClip.md).

```csharp
using UnityEngine;

// The Audio Source component has an AudioClip option.  The audio
// played in this example comes from AudioClip and is called audioData.

[RequireComponent(typeof(AudioSource))]
public class ExampleScript : MonoBehaviour
{
    AudioSource audioData;

    void Start()
    {
        audioData = GetComponent<AudioSource>();
        audioData.Play(0);
        Debug.Log("started");
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 70, 150, 30), "Pause"))
        {
            audioData.Pause();
            Debug.Log("Pause: " + audioData.time);
        }

        if (GUI.Button(new Rect(10, 170, 150, 30), "Continue"))
        {
            audioData.UnPause();
        }
    }
}
```

Additional resources: [Stop](AudioSource.Stop.md), [Pause](AudioSource.Pause.md), [clip](AudioSource-clip.md) and [PlayScheduled](AudioSource.PlayScheduled.md) functions.
