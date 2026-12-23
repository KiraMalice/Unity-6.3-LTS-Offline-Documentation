---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.html"
source_sha256: dffb69e5459b3cbd289c2d57e0c83716af047d7add548a48771431d080cfa844
---

# Logger

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

  

Implements interfaces:[ILogger](ILogger.md), [ILogHandler](ILogHandler.md)

## Declaration

```csharp

```

### Description

Initializes a new instance of the Logger.

Create a new instance or use default [Debug.unityLogger](Debug-unityLogger.md).
Additional resources: [ILogger](ILogger.md), [ILogHandler](ILogHandler.md).

```csharp
using UnityEngine;
using System.Collections;
using System.IO;
using System;

public class MyLogHandler : ILogHandler
{
    public void LogFormat(LogType logType, UnityEngine.Object context, string format, params object[] args)
    {
        Debug.unityLogger.logHandler.LogFormat(logType, context, format, args);
    }

    public void LogException(Exception exception, UnityEngine.Object context)
    {
        Debug.unityLogger.LogException(exception, context);
    }
}

public class MyGameClass : MonoBehaviour
{
    private static string kTAG = "MyGameTag";
    private Logger myLogger;

    void Start()
    {
        myLogger = new Logger(new MyLogHandler());

        myLogger.Log(kTAG, "MyGameClass Start.");
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [filterLogType](Logger-filterLogType.md) | To selective enable debug log message. |
| [logEnabled](Logger-logEnabled.md) | To runtime toggle debug logging [ON/OFF]. |
| [logHandler](Logger-logHandler.md) | Set Logger.ILogHandler. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Logger](Logger-ctor.md) | Create a custom Logger. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsLogTypeAllowed](Logger.IsLogTypeAllowed.md) | Check logging is enabled based on the LogType. |
| [Log](Logger.Log.md) | Logs message to the Unity Console using default logger. |
| [LogError](Logger.LogError.md) | A variant of Logger.Log that logs an error message. |
| [LogException](Logger.LogException.md) | A variant of Logger.Log that logs an exception message. |
| [LogFormat](Logger.LogFormat.md) | Logs a formatted message. |
| [LogWarning](Logger.LogWarning.md) | A variant of Logger.Log that logs an warning message. |
