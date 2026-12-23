---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UnityEngine.UnityWebRequestModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UnityEngine.UnityWebRequestModule.html"
source_sha256: daa7f0f88ff8597d3f782467d13e8f3a1404d0b314a8b627c2d54671dad095eb
---

# UnityEngine.UnityWebRequestModule

## Declaration

```csharp

```

### Description

The UnityWebRequest module lets you communicate with http services.

### Classes

| Class | Description |
| --- | --- |
| [CertificateHandler](Networking.CertificateHandler.md) | Responsible for rejecting or accepting certificates received on https requests. |
| [DownloadHandler](Networking.DownloadHandler.md) | Manage and process HTTP response body data received from a remote server. |
| [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md) | A general-purpose DownloadHandler implementation which stores received data in a native byte buffer. |
| [DownloadHandlerFile](Networking.DownloadHandlerFile.md) | Download handler for saving the downloaded data to file. |
| [DownloadHandlerScript](Networking.DownloadHandlerScript.md) | An abstract base class for custom, scriptable DownloadHandler implementations. |
| [MultipartFormDataSection](Networking.MultipartFormDataSection.md) | A helper object for form sections containing generic, non-file data. |
| [MultipartFormFileSection](Networking.MultipartFormFileSection.md) | A helper object for adding file uploads to multipart forms via the [IMultipartFormSection] API. |
| [UnityWebRequest](Networking.UnityWebRequest.md) | Provides methods to communicate with web servers. |
| [UnityWebRequestAsyncOperation](Networking.UnityWebRequestAsyncOperation.md) | Asynchronous operation object returned from UnityWebRequest.SendWebRequest().You can yield until it continues, register an event handler with AsyncOperation.completed, or manually check whether it's done (AsyncOperation.isDone) or progress (AsyncOperation.progress). |
| [UploadHandler](Networking.UploadHandler.md) | Helper object for UnityWebRequests. Manages the buffering and transmission of body data during HTTP requests. |
| [UploadHandlerFile](Networking.UploadHandlerFile.md) | A specialized UploadHandler that reads data from a given file and sends raw bytes to the server as the request body. |
| [UploadHandlerRaw](Networking.UploadHandlerRaw.md) | A general-purpose UploadHandler subclass, using a native-code memory buffer. |
| [WWWForm](WWWForm.md) | Helper class to generate form data to post to web servers using the UnityWebRequest or WWW classes. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [HttpForcedVersion](Networking.HttpForcedVersion.md) | The version of HTTP to force when using UnityWebRequest. |
