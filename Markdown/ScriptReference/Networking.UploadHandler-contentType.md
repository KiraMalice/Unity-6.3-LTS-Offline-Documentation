---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UploadHandler-contentType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UploadHandler-contentType.html"
source_sha256: a14f59a24e023b33cccf0e27c3064eca8cc650c1c37f9e1189e175e05a76257d
---

# [UploadHandler](Networking.UploadHandler.md).contentType

## Declaration

```csharp
public string contentType;
```

### Description

Determines the default `Content-Type` header which will be transmitted with the outbound HTTP request.

If the parent [UnityWebRequest](Networking.UnityWebRequest.md) does not have a custom `Content-Type` header set, then the value of this property will be used to determine the value of the `Content-Type` header for the HTTP request.  
  
*Note:* If the parent [UnityWebRequest](Networking.UnityWebRequest.md) has a custom `Content-Type` header set, then the value of this property is ignored. If this property is `null` or an empty string, and the parent [UnityWebRequest](Networking.UnityWebRequest.md) has no custom `Content-Type` header, then a default `Content-Type` will be assigned (usually `application/octet-stream`).  
  
*Default value:* `null`.
