---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-error.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-error.html"
source_sha256: 39903514b9b1541c35021fb9a3a4b107e12e0327bb24bd4a80fe62c6d1d4908b
---

# [UnityWebRequest](Networking.UnityWebRequest.md).error

## Declaration

```csharp
public string error;
```

### Description

A human-readable string describing any system errors encountered by this [UnityWebRequest](Networking.UnityWebRequest.md) object while handling HTTP requests or responses. The default value is `null`. (Read Only)

If the [UnityWebRequest](Networking.UnityWebRequest.md) has not encountered a system error, this property will return `null`. Examples of system errors include socket errors, errors resolving DNS entries, or the redirect limit being exceeded.  
  
**Note:** If the [UnityWebRequest](Networking.UnityWebRequest.md) is complete and the response isn't successful, the error property will be non-empty.  
  
Additional resources: [responseCode](Networking.UnityWebRequest-responseCode.md).
