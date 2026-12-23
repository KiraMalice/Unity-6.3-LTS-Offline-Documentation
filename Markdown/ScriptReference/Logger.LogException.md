---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Logger.LogException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Logger.LogException.html"
source_sha256: c5ebe75713dfd4c2fb1485ee50a399d7e4e14e17a0d91f2eaa964cb5a63b1059
---

# [Logger](Logger.md).LogException

## Declaration

```csharp
public void LogException(Exception exception);
```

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

A variant of [Logger.Log](Logger.Log.md) that logs an exception message.
