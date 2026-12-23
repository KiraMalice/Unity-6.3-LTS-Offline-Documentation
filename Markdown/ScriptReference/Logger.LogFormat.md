---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.LogFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.LogFormat.html"
source_sha256: 7366336f14e487415246602658b7f77193a63b8b9d4478f0f578ed905ff3c24a
---

# [Logger](Logger.md).LogFormat

## Declaration

```csharp
public void LogFormat(LogType logType,
string format,
params object[] args);
```

## Declaration

```csharp
public void LogFormat(LogType logType,
Object context,
string format,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| logType | The type of the log message. |
| context | Object to which the message applies. |
| format | A composite format string. |
| args | Format arguments. |

### Description

Logs a formatted message.

For formatting details, see the MSDN documentation on Composite Formatting.
Rich text markup can be used to add emphasis. See the manual page about [rich text](../Manual/StyledText.md) for details of the different markup tags available.
