---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger-ctor.html"
source_sha256: 0f1316f5c158c553ac6f61ea7295e890f4c546acaf4014583c3667bdea8a07d2
---

# Logger Constructor

## Declaration

```csharp
public Logger(ILogHandler logHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| logHandler | Pass in default log handler or custom log handler. |

### Description

Create a custom Logger.

Additional resources: [ILogHandler](ILogHandler.md), [Debug.unityLogger](Debug-unityLogger.md).

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private static string kTAG = "MyGameTag";
    private Logger myLogger;

    void Start()
    {
        myLogger = new Logger(Debug.unityLogger.logHandler);

        myLogger.Log(kTAG, "MyGameClass Start.");
    }
}
```
