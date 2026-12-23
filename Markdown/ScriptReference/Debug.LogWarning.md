---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogWarning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogWarning.html"
source_sha256: 488129e94248c2becd646c8879ecc25f4e14a5b9662af78b40e9fd795228bb7f
---

# [Debug](Debug.md).LogWarning

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogWarning(object message);
```

## Declaration

```csharp
public static void LogWarning(object message,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | String or object to be converted to string representation for display. |
| context | Object to which the message applies. |

### Description

A variant of Debug.Log that logs a warning message to the console.

When you select the message in the Editor's console, the `context` object to which the message applies is highlighted in the Hierarchy window. You can click the hyperlinks in the stack trace to go directly to the relevant lines of code in your code editor.  
  
When the message is a string, rich text markup can be used to add emphasis. See the manual page about [rich text](../Manual/StyledText.md) for details of the different markup tags available.  
  
Additional resources: [Debug.unityLogger](Debug-unityLogger.md), [ILogger](ILogger.md), [Logger.LogWarning](Logger.LogWarning.md).

```csharp
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    private Transform transform;

    void MyGameMethod()
    {
        if (transform == null)
            Debug.LogWarning("A warning assigned to this transform!", transform);
    }
}
```
