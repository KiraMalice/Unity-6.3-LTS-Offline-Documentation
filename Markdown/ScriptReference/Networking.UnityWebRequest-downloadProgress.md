---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-downloadProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-downloadProgress.html"
source_sha256: 3fbd1cd6f1a9a75abe40d8398e004c3e69ebca087714a197200347d18cb6f35a
---

# [UnityWebRequest](Networking.UnityWebRequest.md).downloadProgress

## Declaration

```csharp
public float downloadProgress;
```

### Description

Returns a floating-point value between 0.0 and 1.0, indicating the progress of downloading body data from the server. (Read Only)

**Note:** This property only works if the server’s response contains a Content-Length header and the [UnityWebRequest](Networking.UnityWebRequest.md) has a [DownloadHandler](Networking.DownloadHandler.md) attached to the [downloadHandler](Networking.UnityWebRequest-downloadHandler.md) property.  
  
If the [UnityWebRequest](Networking.UnityWebRequest.md) is complete (either a success or a system error), this property will always return 1. If the [UnityWebRequest](Networking.UnityWebRequest.md) is still communicating with the remote server, and [downloadHandler](Networking.UnityWebRequest-downloadHandler.md) is `null`, this property will return 0.5. If [Send](Networking.UnityWebRequest.Send.md) has not yet been called, this property will return -1.
