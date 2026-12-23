---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.IsLogTypeAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.IsLogTypeAllowed.html"
source_sha256: 2a4d47c12afe35b807ec73af53846febaedcb61fd84317fe2e6f2e9eae23255e
---

# [Logger](Logger.md).IsLogTypeAllowed

## Declaration

```csharp
public bool IsLogTypeAllowed(LogType logType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| logType | The type of the log message. |

### Returns

**bool**
Retrun true in case logs of LogType will be logged otherwise returns false.

### Description

Check logging is enabled based on the LogType.

Return true based on [Logger.filterLogType](Logger-filterLogType.md) and [Logger.logEnabled](Logger-logEnabled.md).
