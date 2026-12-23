---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogFormat.html"
source_sha256: 93211211d756227c9788818073192a98cb597e33be99569ee868ace96f55960b
---

# [Debug](Debug.md).LogFormat

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogFormat(string format,
params object[] args);
```

## Declaration

```csharp
public static void LogFormat(Object context,
string format,
params object[] args);
```

## Declaration

```csharp
public static void LogFormat(LogType logType,
LogOption logOptions,
Object context,
string format,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A composite format string. |
| args | Format arguments. |
| context | Object to which the message applies. |
| logType | Type of message e.g. warn or error etc. |
| logOptions | Option flags to treat the log message special. |

### Description

Logs a formatted message to the Unity Console.

For formatting details, see the MSDN documentation on Composite Formatting.
Rich text markup can be used to add emphasis. See the manual page about [rich text](../Manual/StyledText.md) for details of the different markup tags available.  
  
Additional resources: [Debug.unityLogger](Debug-unityLogger.md), [ILogger](ILogger.md).
