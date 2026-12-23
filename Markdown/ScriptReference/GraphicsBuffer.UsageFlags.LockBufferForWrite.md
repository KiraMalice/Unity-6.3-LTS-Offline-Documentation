---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.UsageFlags.LockBufferForWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.UsageFlags.LockBufferForWrite.html"
source_sha256: a02ac1fb6ede0cf960ef5081da5e8483273ef12ab5c2974cf0fad41ca9ae1d8e
---

# [GraphicsBuffer.UsageFlags](GraphicsBuffer.UsageFlags.md).LockBufferForWrite

## Declaration

```csharp

```

### Description

Enable the LockBufferForWrite and UnlockBufferAfterWrite methods on the GraphicsBuffer. CAUTION: when using this flag, ensure that you do not introduce memory read/write hazards.

With this flag, the buffer can be updated at any time using [GraphicsBuffer.SetData](GraphicsBuffer.SetData.md) and equivalent functions that write data from the CPU.  
The GPU can only read from the buffer, including using it as a copy source. No writes from the GPU are allowed, including using the GPU as a copy destination or a UAV. This means that when using [GraphicsBuffer.Target.Raw](GraphicsBuffer.Target.Raw.md), for example, you can use `ByteAddressBuffer` but not `RWByteAddressBuffer` in an HLSL shader. Using `RWByteAddressBuffer` allows writes into the buffer.  
The buffer can be written to directly from the CPU using [GraphicsBuffer.LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md). For more information, see [GraphicsBuffer.LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md).  
This mode might place the buffer in the CPU visible GPU memory or in GPU visible CPU memory depending on a platform.  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md) [GraphicsBuffer.LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md).
