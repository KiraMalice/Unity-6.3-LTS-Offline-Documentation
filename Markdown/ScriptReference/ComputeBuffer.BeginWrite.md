---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.BeginWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.BeginWrite.html"
source_sha256: 9042893d6b8b35b6c7002ae66c226d7978a2de95a512a02b88d6b46d71e68f1c
---

# [ComputeBuffer](ComputeBuffer.md).BeginWrite

## Declaration

```csharp
public NativeArray<T> BeginWrite(int computeBufferStartIndex,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| computeBufferStartIndex | Offset in number of elements to which the write operation will occur |
| count | Maximum number of elements which will be written |

### Returns

**NativeArray<T>**
A NativeArray of size count

### Description

Begins a write operation to the buffer

Use this to begin a write operation on the buffer. Using this method results in fewer memory copies than using [ComputeBuffer.SetData](ComputeBuffer.SetData.md), and is therefore faster. For compatibility reasons, you can only call this method on buffers where the [ComputeBufferMode](ComputeBufferMode.md) is [ComputeBufferMode.SubUpdates](ComputeBufferMode.SubUpdates.md). If you call this method on a buffer with a different [ComputeBufferMode](ComputeBufferMode.md), Unity will throw an exception.  
  
The returned native array points directly to GPU memory if possible. If it it not possible to write directly to GPU memory, the returned native array points to a temporary buffer in CPU memory. Whether it is possible to write directly to GPU memory depends on many factors, including buffer mode, active graphics device, and hardware support.  
  
Because of this, the contents of the returned array are not guaranteed to reflect the data content of the GPU side buffer. You should therefore use the returned array only for writing to, and not for reading from.  
  
When you have written to the array, call [ComputeBuffer.EndWrite](ComputeBuffer.EndWrite.md) to complete the operation and mark the returned NativeArray as unusable.  
  
The performance of this method will vary depending on whether it can write directly to GPU memory or not, but it will always result in fewer memory copies than using SetData.  
  
The data written to the returned native array must follow the data layout rules of the graphics API in use. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
Additional resources: [ComputeBuffer.SetData](ComputeBuffer.SetData.md), [ComputeBuffer.EndWrite](ComputeBuffer.EndWrite.md)
