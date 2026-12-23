---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger-filterLogType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger-filterLogType.html"
source_sha256: e54ed06f7978381076860c60413a056b5576429785b7e18bce34679f9bd02de5
---

# [Logger](Logger.md).filterLogType

## Declaration

```csharp
public LogType filterLogType;
```

### Description

To selective enable debug log message.

By settings filterLogType to  
  
 [LogType.Log](LogType.Log.md) (default setting) will display all log messages.  
  
 [LogType.Warning](LogType.Warning.md) will display Warning, Assert, Error and Exception log messages.  
  
 [LogType.Assert](LogType.Assert.md) will display Assert, Error and Exception log messages.  
  
 [LogType.Error](LogType.Error.md) will display Error and Exception log messages.  
  
 [LogType.Exception](LogType.Exception.md) will display Exception log messages.

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private static ILogger logger = Debug.unityLogger;
    private static string kTAG = "MyGameTag";

    void Start()
    {
        if (Debug.isDebugBuild)
            logger.filterLogType = LogType.Log;
        else
            logger.filterLogType = LogType.Warning;

        logger.Log(kTAG, "This log will be displayed only in debug build");
        logger.LogError(kTAG, "This log will be displayed in debug and release build");
    }
}
```
