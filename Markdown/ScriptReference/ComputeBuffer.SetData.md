---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.SetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.SetData.html"
source_sha256: 8baf6818934b20a5403319a5bd2ac59cd768c91c1f40ad86cc4df26ef87d68a2
---

# [ComputeBuffer](ComputeBuffer.md).SetData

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

The input data must follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note: Because only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the array to the buffer, the array must only contain elements of a blittable type. If you attempt to use non-blittable types, an exception will be raised.  
  
Additional resources: [GetData](ComputeBuffer.GetData.md), [count](ComputeBuffer-count.md), [stride](ComputeBuffer-stride.md).

---

## Declaration

```csharp
public void SetData(Array data,
int managedBufferStartIndex,
int computeBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetData(List<T> data,
int managedBufferStartIndex,
int computeBufferStartIndex,
int count);
```

## Declaration

```csharp
public void SetData(NativeArray<T> data,
int nativeBufferStartIndex,
int computeBufferStartIndex,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | Array of values to fill the buffer. |
| managedBufferStartIndex | The first element index in data to copy to the compute buffer. |
| computeBufferStartIndex | The first element index in compute buffer to receive the data. |
| count | The number of elements to copy. |

### Description

Partial copy of data values from an array into the buffer.

The input data must follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note: Because only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the array to the buffer, the array must only contain elements of a blittable type. If you attempt to use non-blittable types, an exception will be raised.  
  
Additional resources: [GetData](ComputeBuffer.GetData.md), [count](ComputeBuffer-count.md), [stride](ComputeBuffer-stride.md).
