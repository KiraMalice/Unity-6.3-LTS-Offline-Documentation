---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-logMessageReceived.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-logMessageReceived.html"
source_sha256: 3f67b5384861fcaba5077359de078b9f01b58811d0421e98802abef6040ecb39
---

# [Application](Application.md).logMessageReceived

## Declaration

```csharp

```

### Description

Event that is fired if a log message is received.

This event only ever triggers on the main thread. Use it if your handler requires accessing parts of the Unity API that are restricted to the main thread or if for other reasons your handler isn't thread-safe.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string output = "";
    public string stack = "";

    void OnEnable()
    {
        Application.logMessageReceived += HandleLog;
    }

    void OnDisable()
    {
        Application.logMessageReceived -= HandleLog;
    }

    void HandleLog(string logString, string stackTrace, LogType type)
    {
        output = logString;
        stack = stackTrace;
    }
}
```

Additional resources: [Application.logMessageReceived](Application-logMessageReceived.md), [LogType](LogType.md), [Application.logMessageReceivedThreaded](Application-logMessageReceivedThreaded.md).
