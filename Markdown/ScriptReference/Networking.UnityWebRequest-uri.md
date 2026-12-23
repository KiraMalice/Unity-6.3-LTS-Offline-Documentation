---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-uri.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-uri.html"
source_sha256: 5f6767424857caad32ff558b9993e8d0fc649a19f2b75ec7e2d70198c4697221
---

# [UnityWebRequest](Networking.UnityWebRequest.md).uri

## Declaration

```csharp
public Uri uri;
```

### Description

Defines the target URI for the [UnityWebRequest](Networking.UnityWebRequest.md) to communicate with.

The passed URI must be a full and absolute URI.  
  
This property can't be set after calling [SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md).  
  
If the [UnityWebRequest](Networking.UnityWebRequest.md) encounters and follows redirects, this property updates with the URL to which the [UnityWebRequest](Networking.UnityWebRequest.md) was redirected.  
  
This property works like [url](Networking.UnityWebRequest-url.md) but is faster to set because it requires less validation and pre-processing. However, each time you access its value, a new URI instance is created, which is resource-intensive. The recommended best practice is to use this property when you need a URI object and to use [url](Networking.UnityWebRequest-url.md) when you need a resulting URL.
