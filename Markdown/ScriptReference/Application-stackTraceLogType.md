---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-stackTraceLogType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-stackTraceLogType.html"
source_sha256: ff71e53caff0cb79d3cd9cf903eff3f23c407bf98fccdf421b5ca93ba640488b
---

**Method group is Obsolete**

# [Application](Application.md).stackTraceLogType

## Declaration

```csharp
Obsolete 

public static StackTraceLogType stackTraceLogType;
```

### Description

Obsolete. Use [Application.SetStackTraceLogType](Application.SetStackTraceLogType.md).

Set the stack trace logging options The default value is [StackTraceLogType.ScriptOnly](StackTraceLogType.ScriptOnly.md).  
  
Use this when you want more debugging information printed in log messages. For example, if you set [StackTraceLogType.Full](StackTraceLogType.Full.md), both native and managed stack traces will be included.
