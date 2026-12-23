---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ILogger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ILogger.html"
source_sha256: 61deb0365bbb68c5626ca46fd8b542be1864cb48c92bbc692d628bf5a4a32645
---

# ILogger

interface in
UnityEngine

  

Implements interfaces:[ILogHandler](ILogHandler.md)

## Declaration

```csharp

```

### Description

Interface for custom logger implementation.

Additional resources: [Logger](Logger.md), [Debug.unityLogger](Debug-unityLogger.md) [ILogHandler](ILogHandler.md).

### Properties

| Property | Description |
| --- | --- |
| [filterLogType](ILogger-filterLogType.md) | To selective enable debug log message. |
| [logEnabled](ILogger-logEnabled.md) | To runtime toggle debug logging [ON/OFF]. |
| [logHandler](ILogger-logHandler.md) | Set Logger.ILogHandler. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsLogTypeAllowed](ILogger.IsLogTypeAllowed.md) | Check logging is enabled based on the LogType. |
| [Log](ILogger.Log.md) | Logs message to the Unity Console using default logger. |
| [LogError](ILogger.LogError.md) | A variant of ILogger.Log that logs an error message. |
| [LogException](ILogger.LogException.md) | A variant of ILogger.Log that logs an exception message. |
| [LogFormat](ILogger.LogFormat.md) | Logs a formatted message. |
| [LogWarning](ILogger.LogWarning.md) | A variant of Logger.Log that logs an warning message. |
