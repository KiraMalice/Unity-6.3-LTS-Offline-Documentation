---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.GetResponseHeader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.GetResponseHeader.html"
source_sha256: 6504686cf4faca98c09500db66b931092c396541d75b735daf6bbbed2e16680c
---

# [UnityWebRequest](Networking.UnityWebRequest.md).GetResponseHeader

## Declaration

```csharp
public string GetResponseHeader(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the HTTP header to retrieve. Case-insensitive. |

### Returns

**string**
The value of the HTTP header from the latest HTTP response. If no header with a matching name has been received, or no responses have been received, returns `null`.

### Description

Retrieves the value of a response header from the latest HTTP response received.

In the case that this UnityWebRequest has received multiple responses (such as during redirects), only headers from the newest (or final) response are checked.
