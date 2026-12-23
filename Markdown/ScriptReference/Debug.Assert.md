---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Debug.Assert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Debug.Assert.html"
source_sha256: 0d6532dd71b15d2c2efb8680ec898c0302362f4d7af8e204b5a3c37f29524373
---

# [Debug](Debug.md).Assert

[Switch to Manual](../Manual/class-Debug.md "Go to Debug Component in the Manual")

## Declaration

```csharp
public static void Assert(bool condition);
```

## Declaration

```csharp
public static void Assert(bool condition,
Object context);
```

## Declaration

```csharp
public static void Assert(bool condition,
object message);
```

## Declaration

```csharp
public static void Assert(bool condition,
object message,
Object context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| condition | Condition you expect to be true. |
| context | Object to which the message applies. |
| message | String or object to be converted to string representation for display. |

### Description

Assert a condition and logs an error message to the Unity console on failure.

Message of a type of [LogType.Assert](LogType.Assert.md) is logged.  
  
Note that these methods work only if UNITY\_ASSERTIONS symbol is defined. This means that if you are building assemblies externally, you need to define this symbol otherwise the call becomes a no-op. (For more details see [System.Diagnostics.ConditionalAttribute](https://msdn.microsoft.com/en-us/library/system.diagnostics.conditionalattribute(v=vs.110).aspx) on the MSDN website.
