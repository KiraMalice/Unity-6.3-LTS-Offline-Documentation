---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.LogAssertion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.LogAssertion.html"
source_sha256: 9e5f746952f9ee93b02984acc097124ae02b9c7289c96482bab7120a18846647
---

# [Debug](Debug.md).LogAssertion

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void LogAssertion(object message);
```

## Declaration

```csharp
public static void LogAssertion(object message,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | String or object to be converted to string representation for display. |
| context | Object to which the message applies. |

### Description

A variant of Debug.Log that logs an assertion message to the console.

Message of a type of [LogType.Assert](LogType.Assert.md) is logged.  
  
Note that these methods work only if UNITY\_ASSERTIONS symbol is defined. This means that if you are building assemblies externally, you need to define this symbol otherwise the call becomes a no-op. (For more details see [System.Diagnostics.ConditionalAttribute](https://msdn.microsoft.com/en-us/library/system.diagnostics.conditionalattribute(v=vs.110).aspx) on the MSDN website.
