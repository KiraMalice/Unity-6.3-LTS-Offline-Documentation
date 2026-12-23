---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-clip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-clip.html"
source_sha256: ca7b96e64a1bb45849594cfa4c74723516c9c2d8a6708cb52fa9087b26d39f15
---

# [AudioSource](AudioSource.md).clip

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public AudioClip clip;
```

### Description

The default [AudioClip](AudioClip.md) to play.

AudioSource [clip](AudioSource-clip.md) determines the audio clip that should play next.   
  
When you assign a new audio clip to [clip](AudioSource-clip.md), the old clip it replaces (if any) stops and is replaced by the new one. However, the new clip doesn't automatically play so you need to use [AudioSource.Play](AudioSource.Play.md) (or similar) to play it.

```csharp
// This script outputs a GUI play button. The script plays an audio clip on launch, but if you press the play button it switches to another clip and then plays that one instead. 
// For this script to work, assign it to a GameObject. Then, assign an audio clip in the Inspector, and another clip to the Audio Source.  

using UnityEngine;
using System.Collections;

[RequireComponent(typeof(AudioSource))]
public class AudioSourceClipExample : MonoBehaviour
{
    public AudioClip otherClip;
    AudioSource audio; 

    void Start()
    {
        audio = GetComponent<AudioSource>();
        audio.Play();
    }

    private void OnGUI()
    {
        if (GUI.Button(new Rect(10, 70, 30, 30), "Switch clip"))
        {
            audio.clip = otherClip;
            audio.Play();
        }
    }
}
```
