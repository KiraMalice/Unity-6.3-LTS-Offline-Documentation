---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.GetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.GetData.html"
source_sha256: 82bf0f415c18f163e2cc4cc51bbdff6f6c2009f2d6aaa900b04f80095e383467
---

# [ComputeBuffer](ComputeBuffer.md).GetData

## Declaration

```csharp
public void GetData(Array data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | An array to receive the data. |

### Description

Read data values from the buffer into an array. The array can only use [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) types.

The retrieved data will follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note that this function reads the data back from the GPU, which can be slow. If any GPU work has been submitted that writes to this buffer, Unity waits for the tasks to complete before it retrieves the requested data, guaranteeing this function returns the most up to date results. For this reason, you should use [AsyncGPUReadback](Rendering.AsyncGPUReadback.md) instead because it performs the request in the background, and allows you to check when the result is available, without blocking the main thread.  
  
Note: Only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the buffer to the array, the array's type must be a blittable type. If you attempt to use non-blittable types, an exception will be raised.  
  
Additional resources: [SetData](ComputeBuffer.SetData.md), [count](ComputeBuffer-count.md), [stride](ComputeBuffer-stride.md).

---

## Declaration

```csharp
public void GetData(Array data,
int managedBufferStartIndex,
int computeBufferStartIndex,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | An array to receive the data. |
| managedBufferStartIndex | The first element index in data where retrieved elements are copied. |
| computeBufferStartIndex | The first element index of the compute buffer from which elements are read. |
| count | The number of elements to retrieve. |

### Description

Partial read of data values from the buffer into an array.

The retrieved data will follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Note: Only [blittable](https://docs.microsoft.com/en-us/dotnet/framework/interop/blittable-and-non-blittable-types) data types can be copied from the buffer to the array, the array's type must be a blittable type. If you attempt to use non-blittable types, an exception will be raised.  
  
Additional resources: [SetData](ComputeBuffer.SetData.md), [count](ComputeBuffer-count.md), [stride](ComputeBuffer-stride.md).
