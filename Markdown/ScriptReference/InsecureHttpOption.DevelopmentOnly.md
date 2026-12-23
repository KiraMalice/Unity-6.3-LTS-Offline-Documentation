---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InsecureHttpOption.DevelopmentOnly.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InsecureHttpOption.DevelopmentOnly.html"
source_sha256: a9b0204af99cb2375a3b463bdb3fb207b9ee20717c82656ee5bb5194ba00b106
---

# [InsecureHttpOption](InsecureHttpOption.md).DevelopmentOnly

## Declaration

```csharp

```

### Description

Allow [UnityWebRequest](Networking.UnityWebRequest.md) to use plain text HTTP connections in development builds only.

In development builds, [UnityWebRequest](Networking.UnityWebRequest.md) is allowed to use plain text HTTP connections. Otherwise, it is only allowed to use HTTPS connections.  
  
Choose this option to if you want to use insecure plain text HTTP connections with local servers while developing your application, and secure HTTPS connections in a release build.
