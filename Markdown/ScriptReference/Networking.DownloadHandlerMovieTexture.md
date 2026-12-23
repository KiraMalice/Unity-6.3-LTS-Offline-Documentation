---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerMovieTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerMovieTexture.html"
source_sha256: 8e997ac814e4b0a1e84343c997a1c61a95ac9ff15fd96a798e74da771cc8d1ca
---

**Removed**

# DownloadHandlerMovieTexture

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestAudioModule](UnityEngine.UnityWebRequestAudioModule.md)

## Declaration

```csharp
Obsolete
```

### Description

MovieTexture has been removed. Use [VideoPlayer](Video.VideoPlayer.md) instead.

A specialized [DownloadHandler](Networking.DownloadHandler.md) for creating MovieTexture out of downloaded bytes.
This class is only available on platforms that support MovieTexture.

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
