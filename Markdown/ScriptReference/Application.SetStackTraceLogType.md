---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.SetStackTraceLogType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.SetStackTraceLogType.html"
source_sha256: 80b2a9b38e968cddff50383e31c37a6d2311ac27a4274de812b5fa8bcfec8d71
---

# [Application](Application.md).SetStackTraceLogType

## Declaration

```csharp
public static void SetStackTraceLogType(LogType logType,
StackTraceLogType stackTraceType);
```

### Description

Set stack trace logging options. The default value is [StackTraceLogType.ScriptOnly](StackTraceLogType.ScriptOnly.md).

Useful when you want more debugging information when a log message is printed to the log. For example, if you set [StackTraceLogType.Full](StackTraceLogType.Full.md), both native and managed stack traces will be printed for messages.
