---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-responseCode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-responseCode.html"
source_sha256: 4e193d0d5249fbd9e823b0b1dffd70e08ae4796a10548abf8e5c25fe68481d50
---

# [UnityWebRequest](Networking.UnityWebRequest.md).responseCode

## Declaration

```csharp
public long responseCode;
```

### Description

The numeric HTTP response code returned by the server, such as `200`, `404` or `500`. (Read Only)

If the UnityWebRequest has received multiple responses (due to redirects), then this property will return the response code of the newest (or final) HTTP response.  
  
If the UnityWebRequest has not yet processed a response, this property will return -1.
