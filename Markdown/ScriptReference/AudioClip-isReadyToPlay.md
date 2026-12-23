---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioClip-isReadyToPlay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioClip-isReadyToPlay.html"
source_sha256: f0369f7bc591c2382fd07b6f84fe2ba4a0239e1136593ae1fa93baf98ea90ef9
---

**Method group is Obsolete**

# [AudioClip](AudioClip.md).isReadyToPlay

[Switch to Manual](../Manual/class-AudioClip.md "Go to AudioClip Component in the Manual")

## Declaration

```csharp
Obsolete 

public bool isReadyToPlay;
```

### Description

Returns true if the AudioClip is ready to play (read-only).

This applies to any type of AudioClip, regardless whether they load all data at startup, dynamically in the background or streamed from disk or web. In the first case the property will be true when the whole clip has been loaded, while in the streamed cases it will be true when enough data is buffered to start playback.

```csharp
using UnityEngine;
using UnityEngine.Networking;

public class Example : MonoBehaviour
{
    AudioSource source;

    void Start()
    {
        UnityWebRequest webRequest = UnityWebRequestMultimedia.GetAudioClip("www.example.com", AudioType.UNKNOWN);
        source = GetComponent<AudioSource>();
        source.clip = DownloadHandlerAudioClip.GetContent(webRequest);
    }

    void Update()
    {
        if (!source.isPlaying && source.clip.isReadyToPlay)
        {
            source.Play();
        }
    }
}
```
