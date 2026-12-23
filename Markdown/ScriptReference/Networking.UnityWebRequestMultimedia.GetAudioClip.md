---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequestMultimedia.GetAudioClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequestMultimedia.GetAudioClip.html"
source_sha256: 33bff6871b98850c1d46ed93479eb5bafaae08cf24aa30b27ee10a86ce2d865c
---

# [UnityWebRequestMultimedia](Networking.UnityWebRequestMultimedia.md).GetAudioClip

## Declaration

```csharp
public static Networking.UnityWebRequest GetAudioClip(string uri,
AudioType audioType);
```

## Declaration

```csharp
public static Networking.UnityWebRequest GetAudioClip(Uri uri,
AudioType audioType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The URI of the audio clip to download. |
| audioType | The type of audio encoding for the downloaded audio clip. See [AudioType](AudioType.md). |

### Returns

**UnityWebRequest**
A [UnityWebRequest](Networking.UnityWebRequest.md) properly configured to download an audio clip and convert it to an [AudioClip](AudioClip.md).

### Description

Create a [UnityWebRequest](Networking.UnityWebRequest.md) to download an audio clip via HTTP GET and create an [AudioClip](AudioClip.md) based on the retrieved data.

This method creates a [UnityWebRequest](Networking.UnityWebRequest.md) and sets the target URL to the string `uri` argument. This method sets no other flags or custom headers.  
  
This method attaches a [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md) object to the [UnityWebRequest](Networking.UnityWebRequest.md). [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md) is a specialized [DownloadHandler](Networking.DownloadHandler.md). It is optimized for storing data which is to be used as an audio clip in the Unity Engine. Using this class significantly reduces memory reallocation compared to downloading raw bytes and creating an audio clip manually in script.  
  
This method attaches no [UploadHandler](Networking.UploadHandler.md) to the [UnityWebRequest](Networking.UnityWebRequest.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyBehaviour : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(GetAudioClip());
    }

    IEnumerator GetAudioClip()
    {
        using (UnityWebRequest www = UnityWebRequestMultimedia.GetAudioClip("https://www.my-server.com/audio.ogg", AudioType.OGGVORBIS))
        {
            yield return www.SendWebRequest();

            if (www.result == UnityWebRequest.Result.ConnectionError)
            {
                Debug.Log(www.error);
            }
            else
            {
                AudioClip myClip = DownloadHandlerAudioClip.GetContent(www);
            }
        }
    }
}
```
