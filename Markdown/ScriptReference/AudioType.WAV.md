---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioType.WAV.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioType.WAV.html"
source_sha256: edc0192d8ecc6785e9b9477b50fee133ec6eb4f9aba6f7b3c958f41c2c7a150b
---

# [AudioType](AudioType.md).WAV

## Declaration

```csharp

```

### Description

The audio file you want to stream has the Microsoft WAV audio file format.

Use this enumeration value to ensure the format type of the audio file has the Microsoft WAV audio file format. Use this audio type for files with the extension `.wav`. If the audio file has a different format, Unity might not play the audio correctly.

```csharp
// This script streams a Microsoft WAV audio file from the web. 
// First though you need to switch out the url to a valid url of a WAV audio file hosted on the web. 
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
        string url = "https://www.your-website.com/wavsound.wav";

        // Stream audio, store it as an audio clip and play it. Make sure it has the WAV audio format. 
        using (UnityWebRequest www = UnityWebRequestMultimedia.GetAudioClip(url, AudioType.WAV))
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
