---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-disposeDownloadHandlerOnDispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-disposeDownloadHandlerOnDispose.html"
source_sha256: 95324f7f264cea5d2a3c9fe7a8539062fe06292117d1efdbbec50449c43455e5
---

# [UnityWebRequest](Networking.UnityWebRequest.md).disposeDownloadHandlerOnDispose

## Declaration

```csharp
public bool disposeDownloadHandlerOnDispose;
```

### Description

If true, any [DownloadHandler](Networking.DownloadHandler.md) attached to this [UnityWebRequest](Networking.UnityWebRequest.md) will have [DownloadHandler.Dispose](Networking.DownloadHandler.Dispose.md) called automatically when [UnityWebRequest.Dispose](Networking.UnityWebRequest.Dispose.md) is called.

Default: true.  
  
If no [DownloadHandler](Networking.DownloadHandler.md) is attached to this [UnityWebRequest](Networking.UnityWebRequest.md), this property has no effect.
