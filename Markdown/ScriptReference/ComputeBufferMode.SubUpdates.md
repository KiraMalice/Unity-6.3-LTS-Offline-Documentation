---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferMode.SubUpdates.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferMode.SubUpdates.html"
source_sha256: adab5a03da32ba66b552dd39d4155ddec6b40f1aa0b8d37b5852c40aa423dc3c
---

# [ComputeBufferMode](ComputeBufferMode.md).SubUpdates

## Declaration

```csharp

```

### Description

Dynamic, unsynchronized access to the buffer.

Same as [ComputeBufferMode.Dynamic](ComputeBufferMode.Dynamic.md) except Unity does not perform any CPU-GPU synchronization; if the user modifies an area of the buffer where the GPU is currently reading from, the results are undefined. For example, this mode together with [GraphicsFence](Rendering.GraphicsFence.md) can be used to implement circular buffers.
