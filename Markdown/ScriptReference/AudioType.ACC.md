---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioType.ACC.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioType.ACC.html"
source_sha256: 5ac81058001d81baa287283df085f5be0c4dcbb1f50f6006a55cb806da8f01e9
---

# [AudioType](AudioType.md).ACC

## Declaration

```csharp

```

### Description

The audio file you want to stream has the Advanced Audio Coding (AAC) digital audio file format. Unity doesn’t natively support this format.

Use this enumeration value to ensure the format type of the audio file has the ACC audio file format. If it has a different format, Unity might not play the audio correctly. Use this audio type for files with the extension `.aac`.

```csharp
// This script streams an AAC audio file from the web. 
// First though you need to switch out the url to a valid url of an AAC audio file hosted on the web. 
// Attach this script to a GameObject. 
  
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class AudioTypeExample : MonoBehaviour
{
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
        string url = "https://www.your-website.com/aacsound.aac";

        // Stream audio, store it as an audio clip and play it. Make sure it has the AAC audio format. 
        using (UnityWebRequest www = UnityWebRequestMultimedia.GetAudioClip(url, AudioType.ACC))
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
