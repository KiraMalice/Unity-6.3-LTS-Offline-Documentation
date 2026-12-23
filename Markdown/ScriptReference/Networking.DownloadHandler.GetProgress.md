---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.GetProgress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.GetProgress.html"
source_sha256: 31cc90dfc7da88a5cb0656e3e0f006aadc63320c235825217b1356c27504d1ad
---

# [DownloadHandler](Networking.DownloadHandler.md).GetProgress

## Declaration

```csharp
protected float GetProgress();
```

### Returns

**float**
The return value for [UnityWebRequest.downloadProgress](Networking.UnityWebRequest-downloadProgress.md).

### Description

Callback, invoked when [UnityWebRequest.downloadProgress](Networking.UnityWebRequest-downloadProgress.md) is accessed.

This callback will be invoked when scripts access the [UnityWebRequest.downloadProgress](Networking.UnityWebRequest-downloadProgress.md) property on this DownloadHandler's parent [UnityWebRequest](Networking.UnityWebRequest.md). The return value of this method will be returned as the value of the [UnityWebRequest.downloadProgress](Networking.UnityWebRequest-downloadProgress.md) property.  
  
This callback will be invoked on the main thread.  
  
If not overridden, the default behavior of this callback is to return `0.5`.
