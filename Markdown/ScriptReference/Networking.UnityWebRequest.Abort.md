---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Abort.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Abort.html"
source_sha256: dda07c240fc66dfea9197c973b85e8a50953c4a812af508cbfffb6519f4d69c6
---

# [UnityWebRequest](Networking.UnityWebRequest.md).Abort

## Declaration

```csharp
public void Abort();
```

### Description

If in progress, halts the UnityWebRequest as soon as possible.

This method may be called at any time. If the UnityWebRequest has not already completed, the UnityWebRequest will halt uploading or downloading data as soon as possible. Aborted UnityWebRequests are considered to have encountered a system error. Depending upon the type of error, the [result](Networking.UnityWebRequest-result.md) property will return one of the error values: [ConnectionError](Networking.UnityWebRequest.Result.ConnectionError.md), [ProtocolError](Networking.UnityWebRequest.Result.ProtocolError.md), or [DataProcessingError](Networking.UnityWebRequest.Result.DataProcessingError.md). The [error](Networking.UnityWebRequest-error.md) property will be `Request Aborted`.  
  
If this method is called prior to calling [Send](Networking.UnityWebRequest.Send.md), then the UnityWebRequest will abort immediately after the call to [Send](Networking.UnityWebRequest.Send.md).  
  
Calls to this method have no effect after this UnityWebRequest has encountered a different error, or has successfully finished communicating with the remote server.
