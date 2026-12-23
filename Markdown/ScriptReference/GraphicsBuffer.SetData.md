---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.SetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.SetData.html"
source_sha256: 8f3c5d377fd27c1ddae3f0f76989c569fdd79d7a086516d0e64d0db60ebe2665
---

# [GraphicsBuffer](GraphicsBuffer.md).SetData

## Declaration

```csharp
public void SetData(Array data);
```

## Declaration

```csharp
public void SetData(List<T> data);
```

## Declaration

```csharp
public void SetData(NativeArray<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Array of values to fill the buffer. |

### Description

Set the buffer with values from an array.

---

## Declaration

```csharp
public void SetData(Array data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetData(List<T> data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetData(NativeArray<T> data,
int nativeBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Array of values to fill the buffer. |
| managedBufferStartIndex | The first element index in data to copy to the graphics buffer. |
| count | The number of elements to copy. |
| graphicsBufferStartIndex | The first element index in the graphics buffer to receive the data. |

### Description

Partial copy of data values from an array into the buffer.
