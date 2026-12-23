---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-isDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-isDone.html"
source_sha256: affd258e716ee909e3c12869f614f87d9200bd47b12c5ed79bc8992e7e51f7f2
---

# [UnityWebRequest](Networking.UnityWebRequest.md).isDone

## Declaration

```csharp
public bool isDone;
```

### Description

Returns `true` after the [UnityWebRequest](Networking.UnityWebRequest.md) has finished communicating with the remote server. (Read Only)

This property will return `true` both when the [UnityWebRequest](Networking.UnityWebRequest.md) finishes successfully, or when it encounters a system error. All post-download processing by the [DownloadHandler](Networking.DownloadHandler.md) (if any) will be completed before this property returns `true`.  
  
Additional resources: [isNetworkError](Networking.UnityWebRequest-isNetworkError.md), [isHttpError](Networking.UnityWebRequest-isHttpError.md).
