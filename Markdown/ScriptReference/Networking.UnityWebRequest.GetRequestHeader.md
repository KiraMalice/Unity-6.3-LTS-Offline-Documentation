---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.GetRequestHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.GetRequestHeader.html"
source_sha256: 13049eb07ae2b1fc4151329cb196cb8b74cf0a3f7b827c58fc18994248f581af
---

# [UnityWebRequest](Networking.UnityWebRequest.md).GetRequestHeader

## Declaration

```csharp
public string GetRequestHeader(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the custom request header. Case-insensitive. |

### Returns

**string**
The value of the custom request header. If no custom header with a matching name has been set, returns an empty string.

### Description

Retrieves the value of a custom request header.

This method retrieves the value of custom (i.e. user-set) request headers. These are the headers which will be transmitted *to* the remote server as part of the HTTP request.  
  
Additional resources: [SetRequestHeader](Networking.UnityWebRequest.SetRequestHeader.md).
