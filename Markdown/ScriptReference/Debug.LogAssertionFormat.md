---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogAssertionFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogAssertionFormat.html"
source_sha256: c8c153c230a425a75aa55cb4bc2d7001f7cde27695b4fef07a0d3956b6756896
---

# [Debug](Debug.md).LogAssertionFormat

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogAssertionFormat(string format,
params object[] args);
```

## Declaration

```csharp
public static void LogAssertionFormat(Object context,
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

Logs a formatted assertion message to the Unity console.

Note that these methods work only if UNITY\_ASSERTIONS symbol is defined. This means that if you are building assemblies externally, you need to define this symbol otherwise the call becomes a no-op. (For more details see [System.Diagnostics.ConditionalAttribute](https://msdn.microsoft.com/en-us/library/system.diagnostics.conditionalattribute(v=vs.110).aspx) on the MSDN website.
