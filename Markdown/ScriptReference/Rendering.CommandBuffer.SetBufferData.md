---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetBufferData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetBufferData.html"
source_sha256: 853995f4fcdf84089c4f5e9bd6c9102faf1d3bd4538dbbe5268dd76d9b565c2d
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetBufferData

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
Array data);
```

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
List<T> data);
```

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
NativeArray<T> data);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
Array data);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
List<T> data);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
NativeArray<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | The destination buffer. |
| data | Array of values to fill the buffer. |

### Description

Adds a command to set the buffer with values from an array.

The input data must follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note: Because only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the array to the buffer, the array must only contain elements of a blittable type. If you attempt to use non-blittable types, an exception will be raised.

---

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
Array data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
NativeArray<T> data,
int nativeBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetBufferData(ComputeBuffer buffer,
List<T> data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
Array data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
NativeArray<T> data,
int nativeBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetBufferData(GraphicsBuffer buffer,
List<T> data,
int managedBufferStartIndex,
int graphicsBufferStartIndex,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buffer | The destination buffer. |
| data | Array of values to fill the buffer. |
| managedBufferStartIndex | The first element index in data to copy to the compute buffer. |
| graphicsBufferStartIndex | The first element index in compute buffer to receive the data. |
| count | The number of elements to copy. |
| nativeBufferStartIndex | The first element index in data to copy to the compute buffer. |

### Description

Adds a command to process a partial copy of data values from an array into the buffer.

The input data must follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note: Because only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the array to the buffer, the array must only contain elements of a blittable type. If you attempt to use non-blittable types, an exception will be raised.
