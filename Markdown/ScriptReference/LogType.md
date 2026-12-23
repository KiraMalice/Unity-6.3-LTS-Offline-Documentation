---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LogType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LogType.html"
source_sha256: daec2b71afe6862adfae59ae738e33b8f5e67831053e49c0ed17f8937ae7faef
---

# LogType

enumeration

## Declaration

```csharp

```

### Description

The type of the log message in Debug.unityLogger.Log or delegate registered with Application.RegisterLogCallback.

Additional resources: [Logger](Logger.md), [ILogger](ILogger.md), [Debug.unityLogger](Debug-unityLogger.md), [Application](Application.md).RegisterLogCallback.

### Properties

| Property | Description |
| --- | --- |
| [Error](LogType.Error.md) | LogType used for Errors. |
| [Assert](LogType.Assert.md) | LogType used for Asserts. (These could also indicate an error inside Unity itself.) |
| [Warning](LogType.Warning.md) | LogType used for Warnings. |
| [Log](LogType.Log.md) | LogType used for regular log messages. |
| [Exception](LogType.Exception.md) | LogType used for Exceptions. |
