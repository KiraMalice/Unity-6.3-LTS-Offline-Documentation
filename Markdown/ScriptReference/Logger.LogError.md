---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.LogError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.LogError.html"
source_sha256: 570ef3eb4ddbba19e7a3909c6a9e5dbf9469b7b8233299750f8992e43a13c66b
---

# [Logger](Logger.md).LogError

## Declaration

```csharp
public void LogError(string tag,
object message);
```

## Declaration

```csharp
public void LogError(string tag,
object message,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | Used to identify the source of a log message. It usually identifies the class where the log call occurs. |
| message | String or object to be converted to string representation for display. |
| context | Object to which the message applies. |

### Description

A variant of [Logger.Log](Logger.Log.md) that logs an error message.

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private static ILogger logger = Debug.unityLogger;
    private static string kTAG = "MyGameTag";
    private Transform tr;

    void MyGameMethod()
    {
        if (tr == null)
        {
            logger.LogError(kTAG, "memberVariable must be set to point to a Transform.", tr);

            Debug.unityLogger.LogError(kTAG, "Failed! to set Transform",  tr);
        }
    }
}
```

Note that this pauses the editor when 'ErrorPause' is enabled.
