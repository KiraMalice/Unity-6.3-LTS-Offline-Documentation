---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerFile.html"
source_sha256: fcb455ea607bb6c9df497d6126b7ced8ae8d80ccd5dc02257a43cdbc83132d59
---

# DownloadHandlerFile

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Download handler for saving the downloaded data to file.

This specialized download handler writes all downloaded bytes directly to file. This can help avoid high memory usage.  
  
You can't retrieve data from this download handler. Instead, you work with the resulting file when the download is complete.

```csharp
using System.Collections;
using System.IO;
using UnityEngine;
using UnityEngine.Networking;

public class FileDownloader : MonoBehaviour {

    void Start () {
        StartCoroutine(DownloadFile());
    }

    IEnumerator DownloadFile() {
        var uwr = new UnityWebRequest("https://unity3d.com/", UnityWebRequest.kHttpVerbGET);
        string path = Path.Combine(Application.persistentDataPath, "unity3d.html");
        uwr.downloadHandler = new DownloadHandlerFile(path);
        yield return uwr.SendWebRequest();
        if (uwr.result != UnityWebRequest.Result.Success)
            Debug.LogError(uwr.error);
        else
            Debug.Log("File successfully downloaded and saved to " + path);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [removeFileOnAbort](Networking.DownloadHandlerFile-removeFileOnAbort.md) | Should the created file be removed if download is aborted (manually or due to an error). Default: false. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DownloadHandlerFile](Networking.DownloadHandlerFile-ctor.md) | Creates a new instance and a file on disk where downloaded data will be written to. |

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
