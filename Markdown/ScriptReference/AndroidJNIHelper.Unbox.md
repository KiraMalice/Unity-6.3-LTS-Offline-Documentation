---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNIHelper.Unbox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNIHelper.Unbox.html"
source_sha256: a8af206777d95176f420b4db597df286aa6f4d7b171e730e153ac0318b15e15c
---

# [AndroidJNIHelper](AndroidJNIHelper.md).Unbox

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out sbyte value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out short value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out int value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out long value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out float value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out double value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out char value);
```

## Declaration

```csharp
public static void Unbox(IntPtr obj,
out bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | A Java object that is a counterpart of a primitive type of the value parameter. |
| value | Destination for the primitive value of obj. |

### Description

Converts Java object of a boxed type to its primitive counterpart.

Each primitive type in Java has a counterpart class, for example java.lang.Integer class is a counterpart for primitive type int.
Note, that this methods is designed Java object to be of the correct type depending of the value you want to get. Fix example, if value is short, then obj is expected to be of type java.lang.Short, though in practice any descendant of java.lang.Number should work for any numeric destination, possibly with rounding or loss.
