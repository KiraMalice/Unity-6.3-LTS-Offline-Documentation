---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.LogCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.LogCallback.html"
source_sha256: d0ff35c091c4901a3028e884cdf28a5a84d6aa20bc4edbd4be63c18495cd3276
---

# [Application](Application.md).LogCallback

## Declaration

```csharp
public delegate void LogCallback(string condition,
string stackTrace,
LogType type);
```

### Description

Use this delegate type with [Application.logMessageReceived](Application-logMessageReceived.md) or [Application.logMessageReceivedThreaded](Application-logMessageReceivedThreaded.md) to monitor what gets logged.

Additional resources: [Application.logMessageReceived](Application-logMessageReceived.md), [Application.logMessageReceivedThreaded](Application-logMessageReceivedThreaded.md), [LogType](LogType.md).
