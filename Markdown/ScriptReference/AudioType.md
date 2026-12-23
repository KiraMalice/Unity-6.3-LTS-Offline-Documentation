---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioType.html"
source_sha256: 91c6761f34b46d1f21659d9d04d587b888963f63a53493930ec72d1ad255478d
---

# AudioType

enumeration

## Declaration

```csharp

```

### Description

The format type of the imported (native) data.

Use this enumeration to specify the format type of the audio file you want to play. This is mostly useful if you stream your audio from a server with [UnityWebRequestMultimedia.GetAudioClip](Networking.UnityWebRequestMultimedia.GetAudioClip.md). For example, if you want to stream a file with the .ogg file extension, use [AudioType.OGGVORBIS](AudioType.OGGVORBIS.md).  
  
`UnityWebRequestMultimedia.GetAudioClip(www.your-website.com/your-file.ogg, AudioType.OGGVORBIS));` .  
  
The format types in this enumeration are the types Unity supports natively. For other or unknown format types, use [AudioType.UNKNOWN](AudioType.UNKNOWN.md), but note that Unity might not support them. If you use the wrong format, the audio might not play correctly and Unity might throw an error.   
  
Additional resources: [UnityWebRequestMultimedia](Networking.UnityWebRequestMultimedia.md), [DownloadHandlerAudioClip.GetContent](Networking.DownloadHandlerAudioClip.GetContent.md).

```csharp
// This script streams an MP3 audio file from the web. 
// First you have to change the url to a valid link to an MP3 audio file. 
// Attach this script to a GameObject. 


using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyBehaviour : MonoBehaviour
{
    public AudioType audioType;
    AudioSource audioSource;

    void Start()
    {
        // Add an AudioSource to your GameObject. 
        audioSource = gameObject.AddComponent<AudioSource>();
        StartCoroutine(GetAudioClip());
    }

    IEnumerator GetAudioClip()
    {
        // Replace the string with where you host your audio file. 
        string url = "https://www.your-website.com/mp3sound.mp3";

        // Stream audio, store it as an audio clip and play it. Make sure the file has an MPEG audio format. 
        using (UnityWebRequest www = UnityWebRequestMultimedia.GetAudioClip(url, AudioType.MPEG))
        {
            yield return www.SendWebRequest();

            if (www.result == UnityWebRequest.Result.ConnectionError)
            {
                Debug.Log(www.error);
            }
            else
            {
                AudioClip myClip = DownloadHandlerAudioClip.GetContent(www);
                
                audioSource.clip = myClip;  
                audioSource.Play(); 
            }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [UNKNOWN](AudioType.UNKNOWN.md) | The audio file you want to stream has a file format that is unknown to Unity. |
| [ACC](AudioType.ACC.md) | The audio file you want to stream has the Advanced Audio Coding (AAC) digital audio file format. Unity doesn’t natively support this format. |
| [AIFF](AudioType.AIFF.md) | The audio file you want to stream has the Audio Interchange File Format (AIFF) audio file format. Unity doesn’t support this format. |
| [IT](AudioType.IT.md) | The audio file you want to stream has the Impulse Tracker (IT) audio file format. |
| [MOD](AudioType.MOD.md) | The audio file you want to stream has the Protracker / Fasttracker MOD audio file format. |
| [MPEG](AudioType.MPEG.md) | The audio file you want to stream has the MPEG (MP2 or MP3) audio file format. |
| [OGGVORBIS](AudioType.OGGVORBIS.md) | The audio file you want to stream has the Ogg Vorbis audio file format. |
| [S3M](AudioType.S3M.md) | The audio file you want to stream has the ScreamTracker 3 audio file format. |
| [WAV](AudioType.WAV.md) | The audio file you want to stream has the Microsoft WAV audio file format. |
| [XM](AudioType.XM.md) | The audio file you want to stream has the FastTracker 2 XM audio file format. |
| [XMA](AudioType.XMA.md) | The audio file you want to stream has the XBOX XMA audio file format. |
| [VAG](AudioType.VAG.md) | The audio file you want to stream has the VAG audio file format for PlayStation. |
| [AUDIOQUEUE](AudioType.AUDIOQUEUE.md) | The audio file you want to stream uses Apple’s Audio Queue file format. |
