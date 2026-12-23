---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug-unityLogger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug-unityLogger.html"
source_sha256: d54f5bdee2580d63ffba36f96db4564ddac1a78b84aaa9401a69881668745700
---

# [Debug](Debug.md).unityLogger

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static ILogger unityLogger;
```

### Description

Get default debug logger.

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
    }
}
```
