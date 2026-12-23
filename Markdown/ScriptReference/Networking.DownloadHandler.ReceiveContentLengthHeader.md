---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandler.ReceiveContentLengthHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandler.ReceiveContentLengthHeader.html"
source_sha256: 38b777985ec09a3c572e9719bffe69e387c9d45ecb93a223175164a889e2e9d6
---

# [DownloadHandler](Networking.DownloadHandler.md).ReceiveContentLengthHeader

## Declaration

```csharp
protected void ReceiveContentLengthHeader(ulong contentLength);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contentLength | The value of the received `Content-Length` header. |

### Description

Callback, invoked with a `Content-Length` header is received.

This callback is invoked on the main thread.  
  
This callback is only called if a `Content-Length` header is received. If the remote server doesn't transmit a `Content-Length` header, but includes body data, then it's possible for ReceiveData to be invoked without receiving a call to this method.  
  
This callback might be invoked more than once. For example, if a redirect is encountered that has a `Content-Length` header, followed by a standard response, which also has a `Content-Length` header, this method is invoked twice.
