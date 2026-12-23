---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogException.html"
source_sha256: ed69d8a5dbae16944eb63ad828d948d394a3f7ee9c2bcb2136a3e89090bde298
---

# [Debug](Debug.md).LogException

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogException(Exception exception);
```

## Declaration

```csharp
public static void LogException(Exception exception,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Object to which the message applies. |
| exception | Runtime Exception. |

### Description

A variant of Debug.Log that logs an exception message to the console.

When you select the message in the Editor's console, the `context` object to which the message applies is highlighted in the Hierarchy window. You can click the hyperlinks in the stack trace to go directly to the relevant lines of code in your code editor.  
  
Additional resources: [Debug.unityLogger](Debug-unityLogger.md), [ILogger](ILogger.md), [Logger.LogException](Logger.LogException.md).

```csharp
using System;
using UnityEngine;
using System.Collections;

public class MyGameClass : MonoBehaviour
{
    void MyGameMethod()
    {
        try
        {
            // Do something that can throw an exception
        }
        catch (Exception e)
        {
            Debug.LogException(e, this);
        }
    }
}
```

Note that this pauses the editor when 'ErrorPause' is enabled.
