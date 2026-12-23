---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ILogHandler.LogFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ILogHandler.LogFormat.html"
source_sha256: 67482395b5496949e0b760b6a172b88be0c53c83ba7e3489f8105436ecb05266
---

# [ILogHandler](ILogHandler.md).LogFormat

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
