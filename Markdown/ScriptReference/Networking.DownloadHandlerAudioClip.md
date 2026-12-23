---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip.html"
source_sha256: bc88e559755d9fff1efab2812f19ca08f8f1b9e7e37b3d8987f9861fbd96afb7
---

# DownloadHandlerAudioClip

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestAudioModule](UnityEngine.UnityWebRequestAudioModule.md)

## Declaration

```csharp

```

### Description

A [DownloadHandler](Networking.DownloadHandler.md) subclass specialized for downloading audio data for use as [AudioClip](AudioClip.md) objects.

DownloadHandlerAudioClip stores received data in a pre-allocated Unity [AudioClip](AudioClip.md) object. It is optimized for downloading audio data from Web servers, and may perform audio data decompression and decoding on a worker thread.  
  
For use cases where you wish to download an audio clip via HTTP and use it as an [AudioClip](AudioClip.md) within Unity, usage of this class is strongly recommended.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class AudioDownloader : MonoBehaviour {

    void Start () {
        StartCoroutine(GetAudioClip());
    }

    IEnumerator GetAudioClip() {
        using (var uwr = UnityWebRequestMultimedia.GetAudioClip("https://myserver.com/mysound.ogg", AudioType.OGGVORBIS)) {
            yield return uwr.SendWebRequest();
            if (uwr.result != UnityWebRequest.Result.Success) {
                Debug.LogError(uwr.error);
                yield break;
            }

            AudioClip clip = DownloadHandlerAudioClip.GetContent(uwr);
            // use audio clip
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [audioClip](Networking.DownloadHandlerAudioClip-audioClip.md) | Returns the downloaded AudioClip, or null. (Read Only) |
| [compressed](Networking.DownloadHandlerAudioClip-compressed.md) | Create AudioClip that is compressed in memory.Note: When streamAudio is true, it supersedes compression, and the download handler creates an AudioClip similar to an imported clip with the loadType AudioClipLoadType.Streaming. |
| [streamAudio](Networking.DownloadHandlerAudioClip-streamAudio.md) | Create streaming AudioClip. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip-ctor.md) | Constructor, specifies what kind of audio data is going to be downloaded. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetContent](Networking.DownloadHandlerAudioClip.GetContent.md) | Returns the downloaded AudioClip, or null. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [data](Networking.DownloadHandler-data.md) | Returns the raw bytes downloaded from the remote server, or null. (Read Only) |
| [error](Networking.DownloadHandler-error.md) | Error message describing a failure that occurred inside the download handler. |
| [isDone](Networking.DownloadHandler-isDone.md) | Returns true if this DownloadHandler has been informed by its parent UnityWebRequest that all data has been received, and this DownloadHandler has completed any necessary post-download processing. (Read Only) |
| [nativeData](Networking.DownloadHandler-nativeData.md) | Provides direct access to downloaded data. |
| [text](Networking.DownloadHandler-text.md) | Convenience property. Returns the bytes from data interpreted as a UTF8 string. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.DownloadHandler.Dispose.md) | Signals that this DownloadHandler is no longer being used, and should clean up any resources it is using. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CompleteContent](Networking.DownloadHandler.CompleteContent.md) | Callback, invoked when all data has been received from the remote server. |
| [GetData](Networking.DownloadHandler.GetData.md) | Callback, invoked when the data property is accessed. |
| [GetNativeData](Networking.DownloadHandler.GetNativeData.md) | Provides allocation-free access to the downloaded data as a NativeArray. |
| [GetProgress](Networking.DownloadHandler.GetProgress.md) | Callback, invoked when UnityWebRequest.downloadProgress is accessed. |
| [GetText](Networking.DownloadHandler.GetText.md) | Callback, invoked when the text property is accessed. |
| [ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md) | Callback, invoked with a Content-Length header is received. |
| [ReceiveData](Networking.DownloadHandler.ReceiveData.md) | Callback, invoked as data is received from the remote server. |
