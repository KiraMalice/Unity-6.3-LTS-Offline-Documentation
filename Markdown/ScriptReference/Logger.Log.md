---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.Log.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.Log.html"
source_sha256: 3959590568d35adc309d7fab0e8ace16c8819cae1989ec1b462a8ec6ae9dae69
---

# [Logger](Logger.md).Log

## Declaration

```csharp
public void Log(LogType logType,
object message);
```

## Declaration

```csharp
public void Log(LogType logType,
object message,
Object context);
```

## Declaration

```csharp
public void Log(LogType logType,
string tag,
object message);
```

## Declaration

```csharp
public void Log(LogType logType,
string tag,
object message,
Object context);
```

## Declaration

```csharp
public void Log(object message);
```

## Declaration

```csharp
public void Log(string tag,
object message);
```

## Declaration

```csharp
public void Log(string tag,
object message,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| logType | The type of the log message. |
| tag | Used to identify the source of a log message. It usually identifies the class where the log call occurs. |
| message | String or object to be converted to string representation for display. |
| context | Object to which the message applies. |

### Description

Logs `message` to the Unity Console using default logger.

Additional resources: [ILogger](ILogger.md), [ILogHandler](ILogHandler.md).

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private static ILogger logger = Debug.unityLogger;
    private static string kTAG = "MyGameTag";

    void MyGameMethod()
    {
        logger.Log(kTAG, "Hello");

        Debug.unityLogger.Log(kTAG, "World");

        logger.Log("Hello Logger");
    }
}
```
