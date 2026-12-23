---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.LogWarning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.LogWarning.html"
source_sha256: d898c84387f4f3c7f5a839d37f3810dc18012575baedab98dc6286ea27fe0e81
---

# [Logger](Logger.md).LogWarning

## Declaration

```csharp
public void LogWarning(string tag,
object message);
```

## Declaration

```csharp
public void LogWarning(string tag,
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

A variant of [Logger.Log](Logger.Log.md) that logs an warning message.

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
            logger.LogWarning(kTAG, "memberVariable must be set to point to a Transform.", tr);

            Debug.unityLogger.LogWarning(kTAG, "Failed! to set Transform",  tr);
        }
    }
}
```
