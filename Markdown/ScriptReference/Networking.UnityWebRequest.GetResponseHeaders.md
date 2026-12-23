---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.GetResponseHeaders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.GetResponseHeaders.html"
source_sha256: 781359081c002e4f9977d9ea5c93063dc17546966b7eb3a5bdef5bffbd817094
---

# [UnityWebRequest](Networking.UnityWebRequest.md).GetResponseHeaders

## Declaration

```csharp
public Dictionary<string,string> GetResponseHeaders();
```

### Returns

**Dictionary<string,string>**
A dictionary containing all the response headers received in the latest HTTP response. If no responses have been received, returns `null`.

### Description

Retrieves a dictionary containing all the response headers received by this UnityWebRequest in the latest HTTP response.

In the case that the UnityWebRequest has received multiple responses (such as during redirects), only headers from the latest/final response will be included.  
  
**Note:** This method allocates a new Dictionary object each time it is called. You may wish to cache the return value from this call if you are retrieving it multiple times.
