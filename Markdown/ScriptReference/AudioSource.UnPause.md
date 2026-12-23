---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.UnPause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.UnPause.html"
source_sha256: 10e60dd6399cc8c997f872f67a29d984e5a785be87574ace2191901b481a9d0b
---

# [AudioSource](AudioSource.md).UnPause

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void UnPause();
```

### Description

Unpause the paused playback of this AudioSource.

This function is similar to if you call Play() on a paused AudioSource, except that it will not create a new playback voice if it is not currently paused.  
  
This is also useful if you have paused one-shots and want to resume playback without creating a new playback voice for the attached AudioClip.  
  
If you use `UnPause` on an AudioSource that hasn't played before or has stopped, the audio will not play. This is because `UnPause` resumes the clip from when the clip was last paused. You need to play and then pause the clip before you can unpause it.

```csharp
using UnityEngine;

// The Audio Source component has an AudioClip option.  The audio
// played in this example comes from AudioClip and is called audioData.

[RequireComponent(typeof(AudioSource))]
public class ExampleScript : MonoBehaviour
{
    AudioSource audioSource;

    void Start()
    {
        audioSource = GetComponent<AudioSource>();
        audioSource.Play(0);
        Debug.Log("started");
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(10, 70, 150, 30), "Pause"))
        {
            audioSource.Pause();
            Debug.Log("Pause: " + audioSource.time);
        }

        if (GUI.Button(new Rect(10, 170, 150, 30), "Continue"))
        {
            audioSource.UnPause();
        }
    }
}
```
