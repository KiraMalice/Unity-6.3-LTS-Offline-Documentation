---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.html"
source_sha256: 8d83ffba37c9b97a9be923f66a8eba465c5b9c5b5d4a65d7a8f375d4acb4fa21
---

# DownloadHandler

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Manage and process HTTP response body data received from a remote server.

DownloadHandler objects are helper objects. When attached to a [UnityWebRequest](Networking.UnityWebRequest.md), they define how to handle HTTP response body data received from a remote server. Generally, they are used to buffer, stream and/or process response bodies.  
  
DownloadHandler is a base class. Depending on usage scenario, different specialized classes are available. [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md) provides basic buffering, while [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md) and [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md) provide more efficient solutions for [Texture](Texture.md) and [AssetBundle](AssetBundle.md) downloads.  
  
For custom use cases, see [DownloadHandlerScript](Networking.DownloadHandlerScript.md).  
  
Additional resources: [UnityWebRequest](Networking.UnityWebRequest.md), [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md), [DownloadHandlerTexture](Networking.DownloadHandlerTexture.md), [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md), [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md), [DownloadHandlerScript](Networking.DownloadHandlerScript.md).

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
