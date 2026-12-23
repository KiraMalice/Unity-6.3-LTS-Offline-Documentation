---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-uploadHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-uploadHandler.html"
source_sha256: 07265042e96e94522d5f4b9ff63aa2191b6b6e7752fbd7541f444c64e6766cbf
---

# [UnityWebRequest](Networking.UnityWebRequest.md).uploadHandler

## Declaration

```csharp
public Networking.UploadHandler uploadHandler;
```

### Description

Holds a reference to the [UploadHandler](Networking.UploadHandler.md) object which manages body data to be uploaded to the remote server.

Setting this property to `null` indicates that this [UnityWebRequest](Networking.UnityWebRequest.md) has no body data to upload. See the reference on [UploadHandler](Networking.UploadHandler.md) objects for more information on creating and using UploadHandlers.  
  
This property cannot be set after calling [Send](Networking.UnityWebRequest.Send.md).
