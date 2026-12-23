---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Delete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Delete.html"
source_sha256: 185de484a9b457fb99a70a5ca05e481ef505352224c78246ba5f543e91633434
---

# [UnityWebRequest](Networking.UnityWebRequest.md).Delete

## Declaration

```csharp
public static Networking.UnityWebRequest Delete(string uri);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The URI to which a `DELETE` request should be sent. |

### Returns

**UnityWebRequest**
A UnityWebRequest configured to send an HTTP `DELETE` request.

### Description

Creates a UnityWebRequest configured for HTTP `DELETE`.

This method creates a UnityWebRequest, sets the verb to `DELETE` and sets the target URL to the string argument `uri`. It sets no custom flags or headers.  
  
This method attaches no [DownloadHandler](Networking.DownloadHandler.md) or [UploadHandler](Networking.UploadHandler.md) to the [UnityWebRequest](Networking.UnityWebRequest.md).
