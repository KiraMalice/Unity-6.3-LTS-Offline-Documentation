---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UploadHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UploadHandler.html"
source_sha256: 8c26ac86857642d0951b1ff9eba38b6ac629af9803df872ecdd4aca561e9d786
---

# UploadHandler

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Helper object for [UnityWebRequest](Networking.UnityWebRequest.md)s. Manages the buffering and transmission of body data during HTTP requests.

When attached to a [UnityWebRequest](Networking.UnityWebRequest.md), an UploadHandler object handles all information regarding the buffering and transmission of body data during an HTTP request. By placing data in an UploadHandler and attaching it to a [UnityWebRequest](Networking.UnityWebRequest.md), the [UnityWebRequest](Networking.UnityWebRequest.md) is implicitly instructed to transmit the UploadHandler's data to the remote server. The data will always be delivered as HTTP request body data.  
  
UploadHandler is a base class and cannot be directly instantiated. Currently, two types of UploadHandlers are available: [UploadHandlerRaw](Networking.UploadHandlerRaw.md) and [UploadHandlerFile](Networking.UploadHandlerFile.md).  
  
Additional resources: [UnityWebRequest](Networking.UnityWebRequest.md), [UploadHandlerRaw](Networking.UploadHandlerRaw.md), [UploadHandlerFile](Networking.UploadHandlerFile.md).

### Properties

| Property | Description |
| --- | --- |
| [contentType](Networking.UploadHandler-contentType.md) | Determines the default Content-Type header which will be transmitted with the outbound HTTP request. |
| [data](Networking.UploadHandler-data.md) | The raw data which will be transmitted to the remote server as body data. (Read Only) |
| [progress](Networking.UploadHandler-progress.md) | Returns the proportion of data uploaded to the remote server compared to the total amount of data to upload. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.UploadHandler.Dispose.md) | Signals that this UploadHandler is no longer being used, and should clean up any resources it is using. |
