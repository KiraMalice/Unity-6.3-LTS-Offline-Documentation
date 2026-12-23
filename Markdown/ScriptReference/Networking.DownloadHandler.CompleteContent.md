---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.CompleteContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.CompleteContent.html"
source_sha256: 05df89dabda412e8a1e0c1a9f7777b655ad130249c638c1bea8bd00712655ff1
---

# [DownloadHandler](Networking.DownloadHandler.md).CompleteContent

## Declaration

```csharp
protected void CompleteContent();
```

### Description

Callback, invoked when all data has been received from the remote server.

This callback is guaranteed to be invoked on the main thread. If not overridden, this callback has no default behavior and will no-op.
