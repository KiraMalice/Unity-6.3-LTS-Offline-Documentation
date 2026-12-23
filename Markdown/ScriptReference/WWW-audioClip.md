---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWW-audioClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWW-audioClip.html"
source_sha256: 59dfb563a7a1d92a0588a7adffb508914e44b7dad9f67c2bf7811c32ab66df61
---

**Removed**

# [WWW](WWW.md).audioClip

## Declaration

```csharp
Obsolete 

public Object audioClip;
```

### Description

Returns a [AudioClip](AudioClip.md) generated from the downloaded data (Read Only).

The data must be an audio clip in Ogg(Standalones), MP3(phones), WAV, XM, IT, MOD or S3M format.
The clip will be downloaded completely before it's ready to play.
Use the overloaded GetAudioClip (bool threeD, bool stream) to stream the audio, instead of downloading the entire clip.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string url;
    public AudioSource source;

    IEnumerator Start()
    {
        source = GetComponent<AudioSource>();
        using (var www = new WWW(url))
        {
            yield return www;
            source.clip = www.GetAudioClip();
        }
    }

    void Update()
    {
        if (!source.isPlaying && source.clip.isReadyToPlay)
            source.Play();
    }
}
```
