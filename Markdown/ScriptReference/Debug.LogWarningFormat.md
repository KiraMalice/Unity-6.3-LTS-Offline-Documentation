---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogWarningFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogWarningFormat.html"
source_sha256: 8a84db4975bfeae6de11ccbdf0a0884fe7824a174f2956aa4709509ae88a2a6f
---

# [Debug](Debug.md).LogWarningFormat

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogWarningFormat(string format,
params object[] args);
```

## Declaration

```csharp
public static void LogWarningFormat(Object context,
string format,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A composite format string. |
| args | Format arguments. |
| context | Object to which the message applies. |

### Description

Logs a formatted warning message to the Unity Console.

For formatting details, see the MSDN documentation on Composite Formatting.
Rich text markup can be used to add emphasis. See the manual page about [rich text](../Manual/StyledText.md) for details of the different markup tags available.  
  
Additional resources: [Debug.unityLogger](Debug-unityLogger.md), [ILogger](ILogger.md), [Logger.LogWarning](Logger.LogWarning.md).
