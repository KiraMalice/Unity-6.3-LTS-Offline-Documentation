---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.AssertFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.AssertFormat.html"
source_sha256: 58d2a9787dcfb544f000704f54b19e1128df57357fd9a0680aabe4df45a55bab
---

# [Debug](Debug.md).AssertFormat

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void AssertFormat(bool condition,
string format,
params object[] args);
```

## Declaration

```csharp
public static void AssertFormat(bool condition,
Object context,
string format,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| condition | Condition you expect to be true. |
| format | A composite format string. |
| args | Format arguments. |
| context | Object to which the message applies. |

### Description

Assert a condition and logs a formatted error message to the Unity console on failure.

Note that these methods work only if UNITY\_ASSERTIONS symbol is defined. This means that if you are building assemblies externally, you need to define this symbol otherwise the call becomes a no-op. (For more details see [System.Diagnostics.ConditionalAttribute](https://msdn.microsoft.com/en-us/library/system.diagnostics.conditionalattribute(v=vs.110).aspx) on the MSDN website.
