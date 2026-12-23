---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.ReceiveContentLength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.ReceiveContentLength.html"
source_sha256: 1964d67339b2f70f5fa2ff448a25e1da938b59b5ec17cf195d1e598623cc4624
---

**Method group is Obsolete**

# [DownloadHandler](Networking.DownloadHandler.md).ReceiveContentLength

## Declaration

```csharp
Obsolete 


protected void ReceiveContentLength(int contentLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contentLength | The value of the received `Content-Length` header. |

### Description

Callback, invoked with a `Content-Length` header is received.

Obsolete. Use ReceiveContentLengthHeader instead.
