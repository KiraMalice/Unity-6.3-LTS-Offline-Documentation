---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.html"
source_sha256: 944a5252659e70c60ff41e063bee482f4f99cb96d0850a3432ea9d4733f5f59f
---

# GraphicsBuffer

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

GPU graphics data buffer, for working with geometry or compute shader data.

[ComputeShader](ComputeShader.md) programs often need to read or write arbitrary data from or to memory buffers, and some rendering algorithms need a lower level access or control over geometry data than what is provided by the [Mesh](Mesh.md) class. You can use `GraphicsBuffer` for these cases. You create the buffers from C# scripts, and then fill them with data using either C# scripts or compute shader programs.  
  
A graphics buffer is similar to an array in C#, in that it has a number of elements ([count](GraphicsBuffer-count.md)) of the same size ([stride](GraphicsBuffer-stride.md)). You must supply the intended buffer usage ([target](GraphicsBuffer-target.md)) when you create a GraphicsBuffer; for example, you must pass [GraphicsBuffer.Target.Index](GraphicsBuffer.Target.Index.md) for the buffer to be usable as a geometry index buffer.  
  
When you have finished working with the buffer, you must manually release the GPU memory. You can do this using C# dispose pattern, or by calling [Release](GraphicsBuffer.Release.md).  
  
Additional resources: [Graphics.RenderPrimitivesIndexed](Graphics.RenderPrimitivesIndexed.md), [Graphics.RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md), [Graphics.CopyBuffer](Graphics.CopyBuffer.md), [ComputeShader](ComputeShader.md), [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md), [Material.SetBuffer](Material.SetBuffer.md).

### Properties

| Property | Description |
| --- | --- |
| [bufferHandle](GraphicsBuffer-bufferHandle.md) | The internal handle of this GraphicsBuffer. Only valid until the buffer is disposed of. (Read Only) |
| [count](GraphicsBuffer-count.md) | Number of elements in the buffer (Read Only). |
| [name](GraphicsBuffer-name.md) | The debug label for the graphics buffer (setter only). |
| [stride](GraphicsBuffer-stride.md) | Size of one element in the buffer. For index buffers, this must be either 2 or 4 bytes (Read Only). |
| [target](GraphicsBuffer-target.md) | Target, which specifies the intended target(s) of this GraphicsBuffer (Read Only). |
| [usageFlags](GraphicsBuffer-usageFlags.md) | The flags that specify how this GraphicsBuffer can be used or updated (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [GraphicsBuffer](GraphicsBuffer-ctor.md) | Create a Graphics Buffer. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetData](GraphicsBuffer.GetData.md) | Read data values from the buffer into an array. The array can only use blittable types. |
| [GetNativeBufferPtr](GraphicsBuffer.GetNativeBufferPtr.md) | Retrieve a native (underlying graphics API) pointer to the buffer. |
| [IsValid](GraphicsBuffer.IsValid.md) | Returns true if this graphics buffer is valid, or false otherwise. |
| [LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md) | Begins a write operation to the buffer |
| [Release](GraphicsBuffer.Release.md) | Release a Graphics Buffer. |
| [SetCounterValue](GraphicsBuffer.SetCounterValue.md) | Sets counter value of append/consume buffer. |
| [SetData](GraphicsBuffer.SetData.md) | Set the buffer with values from an array. |
| [UnlockBufferAfterWrite](GraphicsBuffer.UnlockBufferAfterWrite.md) | Ends a write operation to the buffer |

### Static Methods

| Method | Description |
| --- | --- |
| [CopyCount](GraphicsBuffer.CopyCount.md) | Copy the counter value of a GraphicsBuffer into another buffer. |
