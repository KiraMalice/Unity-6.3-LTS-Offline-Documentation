---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.html"
source_sha256: 296c0289785534cdd0c10e758ab4bd530586cee61b7125550a38754b22093d18
---

# ComputeBuffer

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

GPU data buffer, mostly for use with compute shaders.

[ComputeShader](ComputeShader.md) programs often need arbitrary data to be read & written into memory buffers.
ComputeBuffer class is exactly for that - you can create & fill them from script code,
and use them in compute shaders or regular shaders.  
  
Compute buffers are always supported in compute shaders. Compute shader support can be queried runtime using [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md). See the [Compute Shaders](../Manual/class-ComputeShader.md) Manual page for more information about platforms supporting compute shaders. In regular graphics shaders the compute buffer support requires minimum [shader model 4.5](../Manual/SL-ShaderCompileTargets.md).  
  
For a ComputeBuffer that uses a counter, Metal and Vulkan platforms don't have native counters and use separate small buffers that act as counters internally. These small buffers are bound separately from the ComputeBuffer and count towards the limit of possible buffers bound (31 for Metal, based on the device for Vulkan).  
  
On the shader side, ComputeBuffers with default [ComputeBufferType](ComputeBufferType.md) map to `StructuredBuffer<T>` and `RWStructuredBuffer<T>` in HLSL.  
  
Additional resources: [ComputeShader](ComputeShader.md) class, [Shader.SetGlobalBuffer](Shader.SetGlobalBuffer.md), [Material.SetBuffer](Material.SetBuffer.md), [Compute Shaders](../Manual/class-ComputeShader.md) overview.

### Properties

| Property | Description |
| --- | --- |
| [count](ComputeBuffer-count.md) | Number of elements in the buffer (Read Only). |
| [name](ComputeBuffer-name.md) | The debug label for the compute buffer (setter only). |
| [stride](ComputeBuffer-stride.md) | Size of one element in the buffer in bytes (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [ComputeBuffer](ComputeBuffer-ctor.md) | Create a Compute Buffer. |

### Public Methods

| Method | Description |
| --- | --- |
| [BeginWrite](ComputeBuffer.BeginWrite.md) | Begins a write operation to the buffer |
| [EndWrite](ComputeBuffer.EndWrite.md) | Ends a write operation to the buffer |
| [GetData](ComputeBuffer.GetData.md) | Read data values from the buffer into an array. The array can only use blittable types. |
| [GetNativeBufferPtr](ComputeBuffer.GetNativeBufferPtr.md) | Retrieve a native (underlying graphics API) pointer to the buffer. |
| [IsValid](ComputeBuffer.IsValid.md) | Returns true if this compute buffer is valid and false otherwise. |
| [Release](ComputeBuffer.Release.md) | Release a Compute Buffer. |
| [SetCounterValue](ComputeBuffer.SetCounterValue.md) | Sets counter value of append/consume buffer. |
| [SetData](ComputeBuffer.SetData.md) | Set the buffer with values from an array. |

### Static Methods

| Method | Description |
| --- | --- |
| [CopyCount](ComputeBuffer.CopyCount.md) | Copy counter value of append/consume buffer into another buffer. |
