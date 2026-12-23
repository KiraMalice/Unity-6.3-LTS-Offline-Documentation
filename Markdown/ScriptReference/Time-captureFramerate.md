---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Time-captureFramerate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Time-captureFramerate.html"
source_sha256: 1c6aa44690154026ac63a7f6b49446bee9aa9e92d7e9bdd7761c292f862e8265
---

# [Time](Time.md).captureFramerate

## Declaration

```csharp
public static int captureFramerate;
```

### Description

The reciprocal of [Time.captureDeltaTime](Time-captureDeltaTime.md).

`captureFramerate` is the equivalent of (1.0 / [Time.captureDeltaTime](Time-captureDeltaTime.md)) rounded to the nearest integer.  
  
Setting `captureFramerate` also sets [Time.captureDeltaTime](Time-captureDeltaTime.md) to the equivalent inverse.  
  
Note that a value of zero for `captureFramerate` is equivalent to value of zero for `captureDeltaTime`.
