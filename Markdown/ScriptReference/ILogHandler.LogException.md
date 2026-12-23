---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ILogHandler.LogException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ILogHandler.LogException.html"
source_sha256: b74c51d78b699c60df49d2e298ea517fdbeaf8dc7ee8b07fec7849171692e5fc
---

# [ILogHandler](ILogHandler.md).LogException

## Declaration

```csharp
public void LogException(Exception exception,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| exception | Runtime Exception. |
| context | Object to which the message applies. |

### Description

A variant of ILogHandler.LogFormat that logs an exception message.
