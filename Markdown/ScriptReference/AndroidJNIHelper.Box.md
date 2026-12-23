---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.Box.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.Box.html"
source_sha256: 72ac87d569c646fe252a43ddbaa6fc907d7fc8388e203a172f240349ba51ae19
---

# [AndroidJNIHelper](AndroidJNIHelper.md).Box

## Declaration

```csharp
public static IntPtr Box(sbyte value);
```

## Declaration

```csharp
public static IntPtr Box(short value);
```

## Declaration

```csharp
public static IntPtr Box(int value);
```

## Declaration

```csharp
public static IntPtr Box(long value);
```

## Declaration

```csharp
public static IntPtr Box(float value);
```

## Declaration

```csharp
public static IntPtr Box(double value);
```

## Declaration

```csharp
public static IntPtr Box(char value);
```

## Declaration

```csharp
public static IntPtr Box(bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Primitive value to be boxed. |

### Returns

**IntPtr**
A local reference to Java object.

### Description

Convert primitive to it's object counterpart.

Each primitive type in Java has a counterpart class, for example java.lang.Integer class is a counterpart for primitive type int.
