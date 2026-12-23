---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InsecureHttpOption.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InsecureHttpOption.html"
source_sha256: 68acd8cd5ebc6429378261238e0d912fa6383558a386340b9793397e5cba65eb
---

# InsecureHttpOption

enumeration

## Declaration

```csharp

```

### Description

Options for allowing plain text HTTP connections for [UnityWebRequest](Networking.UnityWebRequest.md).

Plain text HTTP connections are not secure, and can make your application vulnerable to security threats. By default, [UnityWebRequest](Networking.UnityWebRequest.md) uses secure HTTPS connections instead.  
  
Use this enum to configure when [UnityWebRequest](Networking.UnityWebRequest.md) is allowed to use HTTP plain text connections.

### Properties

| Property | Description |
| --- | --- |
| [NotAllowed](InsecureHttpOption.NotAllowed.md) | Do not allow UnityWebRequest to use plain text HTTP connections. |
| [DevelopmentOnly](InsecureHttpOption.DevelopmentOnly.md) | Allow UnityWebRequest to use plain text HTTP connections in development builds only. |
| [AlwaysAllowed](InsecureHttpOption.AlwaysAllowed.md) | Allow UnityWebRequest to use plain text HTTP connections at all times. |
