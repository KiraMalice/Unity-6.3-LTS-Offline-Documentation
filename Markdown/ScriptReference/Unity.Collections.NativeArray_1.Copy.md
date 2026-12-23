---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.Copy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.Copy.html"
source_sha256: eaac53c23d879860ca6082b12f3af96235715cd239269702ee70f3bae6d81167
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).Copy

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
NativeArray<T> dst);
```

## Declaration

```csharp
public static void Copy(T[] src,
NativeArray<T> dst);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
NativeArray<T> dst);
```

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
T[] dst);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
T[] dst);
```

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
NativeArray<T> dst,
int length);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
NativeArray<T> dst,
int length);
```

## Declaration

```csharp
public static void Copy(T[] src,
NativeArray<T> dst,
int length);
```

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
T[] dst,
int length);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
T[] dst,
int length);
```

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
int srcIndex,
NativeArray<T> dst,
int dstIndex,
int length);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
int srcIndex,
T[] dst,
int dstIndex,
int length);
```

## Declaration

```csharp
public static void Copy(T[] src,
int srcIndex,
NativeArray<T> dst,
int dstIndex,
int length);
```

## Declaration

```csharp
public static void Copy(NativeArray<T> src,
int srcIndex,
T[] dst,
int dstIndex,
int length);
```

## Declaration

```csharp
public static void Copy(ReadOnly<T> src,
int srcIndex,
NativeArray<T> dst,
int dstIndex,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The data to copy. |
| dst | The array that receives the data. |
| length | A 32-bit integer that represents the number of elements to copy. The integer must be equal to or greater than zero. |
| srcIndex | A 32-bit integer that represents the index in the `src` array where copying begins. |
| dstIndex | A 32-bit integer that represents the index in the `dst` array where storing begins. |

### Description

Copies a range of elements from a source array to a destination array, starting from the source index and copying them to the destination index.
