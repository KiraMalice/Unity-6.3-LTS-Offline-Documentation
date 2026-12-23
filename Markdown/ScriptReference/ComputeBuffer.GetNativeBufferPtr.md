---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer.GetNativeBufferPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer.GetNativeBufferPtr.html"
source_sha256: f41d3447b9b4e568ea5cde59010fd910b1d763403d42ea463ce709e89b3cca98
---

# [ComputeBuffer](ComputeBuffer.md).GetNativeBufferPtr

## Declaration

```csharp
public IntPtr GetNativeBufferPtr();
```

### Returns

**IntPtr**
Pointer to the underlying graphics API buffer.

### Description

Retrieve a native (underlying graphics API) pointer to the buffer.

Use this function to retrieve a pointer/handle corresponding to the compute buffer,
as it is represented in the native graphics API. This can be used to enable
compute buffer data manipulation from [native code plugins](../Manual/native-plugin-interface.md).  
  
Note: When you use the Unity APIs to modify the buffer data, it changes the underlying graphics API native pointer. Call GetNativeBufferPtr to get the new native pointer.  
  
The type of data returned depends on the underlying graphics API: ID3D11Buffer on D3D11,
ID3D12Resource on D3D12, buffer "name" (as GLuint) on OpenGL/ES, MTLBuffer on Metal. Platforms that do
not support compute shaders will always return NULL.  
  
Note that calling this function when using multi-threaded rendering will synchronize with the rendering
thread (a slow operation), so best practice is to set up needed buffer pointers only at initialization
time.  
  
Additional resources: [Native code plugins](../Manual/native-plugin-interface.md).
