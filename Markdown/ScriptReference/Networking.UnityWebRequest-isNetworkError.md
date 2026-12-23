---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-isNetworkError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-isNetworkError.html"
source_sha256: 87ebb6d35f0e5176c794fc36c90e6036c4e16e87ffb33b75fa9900d440367405
---

**Method group is Obsolete**

#

### Description

Returns `true` after this [UnityWebRequest](Networking.UnityWebRequest.md) encounters a system error. (Read Only)

Examples of system errors include failure to resolve a DNS entry, a socket error or a redirect limit being exceeded. When this property returns `true`, the [error](Networking.UnityWebRequest-error.md) property will contain a human-readable string describing the error.  
  
**Note:** Error-type server return codes, such as 404/Not Found and 500/Internal Server Error, are reflected in the [isHttpError](Networking.UnityWebRequest-isHttpError.md) property, not the [isNetworkError](Networking.UnityWebRequest-isNetworkError.md) property.  
  
Additional resources: [responseCode](Networking.UnityWebRequest-responseCode.md), [isHttpError](Networking.UnityWebRequest-isHttpError.md).
