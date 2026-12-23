---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UploadHandlerFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UploadHandlerFile.html"
source_sha256: bf83bde8a9bbdc1cb91471ad495f304f6a30a66c77ea4c2bc4c5dd5ee2f27395
---

# UploadHandlerFile

class in
UnityEngine.Networking

/

Inherits from:[Networking.UploadHandler](Networking.UploadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

A specialized UploadHandler that reads data from a given file and sends raw bytes to the server as the request body.

You can use it to send a large amount of data to the server with a low memory footprint.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class UHFileSample : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(UploadFileData());
    }

    IEnumerator UploadFileData()
    {
        using (var uwr = new UnityWebRequest("https://yourwebsite.com/upload", UnityWebRequest.kHttpVerbPUT))
        {
            uwr.uploadHandler = new UploadHandlerFile("/path/to/file");
            yield return uwr.SendWebRequest();
            if (uwr.result != UnityWebRequest.Result.Success)
                Debug.LogError(uwr.error);
            else
            {
                // file data successfully sent
            }
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [UploadHandlerFile](Networking.UploadHandlerFile-ctor.md) | Create a new upload handler to send data from the given file to the server. |

### Inherited Members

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
