---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-httpForcedVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-httpForcedVersion.html"
source_sha256: dc03a4d3fb06cd1cf08b63232b82b5ab7859a972add4adb0c5994f79b10ceba6
---

# [UnityWebRequest](Networking.UnityWebRequest.md).httpForcedVersion

## Declaration

```csharp
public Networking.HttpForcedVersion httpForcedVersion;
```

### Description

Force the version of HTTP used when making web requests with [UnityWebRequest](Networking.UnityWebRequest.md).

Setting this property to `HttpForcedVersion.NotForced` causes [UnityWebRequest](Networking.UnityWebRequest.md) to use standard negotiation with the server to determine which HTTP version to use.  
  
Using other values causes [UnityWebRequest](Networking.UnityWebRequest.md) to force the web requests to a particular version of HTTP even if insecure HTTP is being used.  
  
*Default value:* `HttpForcedVersion.NotForced`.  
  
Refer to [HttpForcedVersion](Networking.HttpForcedVersion.md) for more information.

```csharp
using UnityEngine.Networking;
public class HttpForcedVersionExample
{
    public static UnityEngine.Networking.UnityWebRequest MakeUnityWebRequestWithForcedHttp2()
    {
        var httpHandler = new UnityEngine.Networking.UnityWebRequest()
        {
            httpForcedVersion = HttpForcedVersion.HTTP2
        };
        return httpHandler;
    }
}
```

Demonstrating how to force web requests to HTTP/2 using `UnityWebRequest`.
