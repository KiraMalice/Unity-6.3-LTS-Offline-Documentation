---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-ctor.html"
source_sha256: 7fb73c161aed19a44dde41a3ccec08b8fe7066f9da6bda190d45b6df5b6489ed
---

# UnityWebRequest Constructor

## Declaration

```csharp
public UnityWebRequest();
```

## Declaration

```csharp
public UnityWebRequest(string url);
```

## Declaration

```csharp
public UnityWebRequest(Uri uri);
```

## Declaration

```csharp
public UnityWebRequest(string url,
string method);
```

## Declaration

```csharp
public UnityWebRequest(Uri uri,
string method);
```

## Declaration

```csharp
public UnityWebRequest(string url,
string method,
Networking.DownloadHandler downloadHandler,
Networking.UploadHandler uploadHandler);
```

## Declaration

```csharp
public UnityWebRequest(Uri uri,
string method,
Networking.DownloadHandler downloadHandler,
Networking.UploadHandler uploadHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| url | The target URL with which this UnityWebRequest will communicate. Also accessible via the [url](Networking.UnityWebRequest-url.md) property. |
| uri | The target URI to which form data will be transmitted. |
| method | HTTP GET, POST, etc. methods. |
| downloadHandler | Replies from the server. |
| uploadHandler | Upload data to the server. |

### Description

Creates a UnityWebRequest with the default options and no attached [DownloadHandler](Networking.DownloadHandler.md) or [UploadHandler](Networking.UploadHandler.md). Default method is `GET`.

The raw constructor is useful for use cases which require detailed custom configuration of a [UnityWebRequest](Networking.UnityWebRequest.md). Most use cases will require the attachment of a [DownloadHandler](Networking.DownloadHandler.md), an [UploadHandler](Networking.UploadHandler.md) or both in order to function propertly.  
  
Additional resources: [Get](Networking.UnityWebRequest.Get.md), [GetTexture](Networking.UnityWebRequest.GetTexture.md), [GetAudioClip](Networking.UnityWebRequest.GetAudioClip.md), [GetAssetBundle](Networking.UnityWebRequest.GetAssetBundle.md), [Head](Networking.UnityWebRequest.Head.md), [Post](Networking.UnityWebRequest.Post.md), [Put](Networking.UnityWebRequest.Put.md), [Delete](Networking.UnityWebRequest.Delete.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class SimpleGetRequest : MonoBehaviour
{
    private const string Url = "https://jsonplaceholder.typicode.com/todos/1";

    void Start()
    {
        StartCoroutine(GetExample());
    }

    private IEnumerator GetExample()
    {
        // Use the constructor: UnityWebRequest(string url, string method)
        // Method can be UnityWebRequest.kHttpVerbGET, "GET", "POST", etc.
        using (UnityWebRequest request = new UnityWebRequest(Url, UnityWebRequest.kHttpVerbGET))
        {
            // Attach a download handler to receive body data
            request.downloadHandler = new DownloadHandlerBuffer();

            // Optionally set headers
            request.SetRequestHeader("Accept", "application/json");

            // Send the request and wait for completion
            yield return request.SendWebRequest();

            if (request.result != UnityWebRequest.Result.Success)
            {
                Debug.LogError($"Request failed: {request.error}");
            }
            else
            {
                // Access the response body
                string json = request.downloadHandler.text;
                Debug.Log($"Response Code: {request.responseCode}");
                Debug.Log($"Body: {json}");
            }
        }
    }
}
```
