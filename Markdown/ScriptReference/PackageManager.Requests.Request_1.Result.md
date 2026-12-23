---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Requests.Request_1.Result.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Requests.Request_1.Result.html"
source_sha256: fd30ec2a8104f6dab4dcfc80587f4113e653a5a6d399f3efed42ccdda7f07099
---

# [Request<T0>](PackageManager.Requests.Request_1.md).Result

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public T Result;
```

### Description

A property that provides access to the result of a completed Package Manager request operation.

- This value is available only upon completion of the request.
- If the request fails, the value is null.
- The type of result varies depending on the request type.
