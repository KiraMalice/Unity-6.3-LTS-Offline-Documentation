---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DedicatedServer.Arguments.TargetFramerate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DedicatedServer.Arguments.TargetFramerate.html"
source_sha256: fa3e340511da1ab4178659f68b53c59d0febec29cb2425442bb6011e1eb7bbd6
---

# [Arguments](DedicatedServer.Arguments.md).TargetFramerate

## Declaration

```csharp
public static Nullable<int> TargetFramerate;
```

### Description

The target frame rate for the dedicated server process. This is the rate at which the server processes frames.

The target frame rate that Unity parses from the `-framerate` command-line flag. If the flag isn't present, Unity uses the value from Dedicated Server Player settings. If no value is configured, this property returns `null`.
When set, Unity applies this value to [Application.targetFrameRate](Application-targetFrameRate.md).  
  
 Additional resources: [Arguments.TargetFramerate](DedicatedServer.Arguments.TargetFramerate.md).
