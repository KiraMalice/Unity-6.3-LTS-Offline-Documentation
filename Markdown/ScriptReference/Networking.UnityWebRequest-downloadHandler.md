---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-downloadHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-downloadHandler.html"
source_sha256: 943c4db1ca37f74f36999a562f7f5e6290758396f4b6846081aa14fefa1dbf01
---

# [UnityWebRequest](Networking.UnityWebRequest.md).downloadHandler

## Declaration

```csharp
public Networking.DownloadHandler downloadHandler;
```

### Description

Holds a reference to a [DownloadHandler](Networking.DownloadHandler.md) object, which manages body data received from the remote server by this [UnityWebRequest](Networking.UnityWebRequest.md).

Setting this property to `null` indicates that this [UnityWebRequest](Networking.UnityWebRequest.md) does not care about the response’s body data; all received body data will be ignored and discarded. See the reference on [DownloadHandler](Networking.DownloadHandler.md) objects for more information on creating and using DownloadHandlers.  
  
This property cannot be changed after calling [Send](Networking.UnityWebRequest.Send.md).  
  
*Default value:* `null`.
