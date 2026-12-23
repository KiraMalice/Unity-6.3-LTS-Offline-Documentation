---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-chunkedTransfer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-chunkedTransfer.html"
source_sha256: 4e8e5cbcda30b447907be6eebf698cef059f2c92cfc8f07c0263ce3a87b3c2b6
---

**Method group is Obsolete**

# [UnityWebRequest](Networking.UnityWebRequest.md).chunkedTransfer

## Declaration

```csharp
Obsolete 

public bool chunkedTransfer;
```

### Description

\*\*Deprecated.\*\*. HTTP/2 and many HTTP/1.1 servers don't support this; we recommend leaving it set to false (default).

This property indicates whether the [UnityWebRequest](Networking.UnityWebRequest.md) should employ the HTTP/1.1 chunked-transfer encoding method, which allows the system to send partial data and be prompted by the server for more data with a 100/Continue HTTP response. This property cannot be changed after calling [Send](Networking.UnityWebRequest.Send.md).  
  
**Note:** On WebGL build targets, this setting is ignored. Instead, the web browser handles protocol negotiations.  
  
**Note:** If this setting is set to true then HTTP/1.1 is forced. Refer to [HttpForcedVersion](Networking.HttpForcedVersion.md) for more information.  
  
*Default value:* `false`.
