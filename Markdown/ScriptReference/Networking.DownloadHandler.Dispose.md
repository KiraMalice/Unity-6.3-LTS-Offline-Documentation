---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.Dispose.html"
source_sha256: f1f674440685530c59b4e5d8e0fff7d41e454987192ae3abd4c1f7f7e9c2617b
---

# [DownloadHandler](Networking.DownloadHandler.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Signals that this [DownloadHandler](Networking.DownloadHandler.md) is no longer being used, and should clean up any resources it is using.

This method must be called once you have finished using a [DownloadHandler] object.  
  
For convenience, [UnityWebRequest](Networking.UnityWebRequest.md) exposes the [UnityWebRequest.disposeDownloadHandlerOnDispose](Networking.UnityWebRequest-disposeDownloadHandlerOnDispose.md) property, which will automatically call this method when [UnityWebRequest.Dispose](Networking.UnityWebRequest.Dispose.md) is called.  
  
If you elect not to use [UnityWebRequest.disposeDownloadHandlerOnDispose](Networking.UnityWebRequest-disposeDownloadHandlerOnDispose.md) (by setting it to false), then you must call Dispose on the [DownloadHandler](Networking.DownloadHandler.md) yourself. This should only be in rare cases, such as when you wish to save the data in the [DownloadHandler](Networking.DownloadHandler.md)'s internal buffer(s) for later processing.
