---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Result.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Result.html"
source_sha256: 4e59892db8decae4a6629a41d57b152f380715ed4d5752e0cd2d6806c85b4b4e
---

# Result

enumeration

## Declaration

```csharp

```

### Description

Defines codes describing the possible outcomes of a UnityWebRequest.

### Properties

| Property | Description |
| --- | --- |
| [InProgress](Networking.UnityWebRequest.Result.InProgress.md) | The request hasn't finished yet. |
| [Success](Networking.UnityWebRequest.Result.Success.md) | The request succeeded. |
| [ConnectionError](Networking.UnityWebRequest.Result.ConnectionError.md) | Failed to communicate with the server. For example, the request couldn't connect or it could not establish a secure channel. |
| [ProtocolError](Networking.UnityWebRequest.Result.ProtocolError.md) | The server returned an error response. The request succeeded in communicating with the server, but received an error as defined by the connection protocol. |
| [DataProcessingError](Networking.UnityWebRequest.Result.DataProcessingError.md) | Error processing data. The request succeeded in communicating with the server, but encountered an error when processing the received data. For example, the data was corrupted or not in the correct format. |
