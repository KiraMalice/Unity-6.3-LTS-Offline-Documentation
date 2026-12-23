---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferMode.Dynamic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferMode.Dynamic.html"
source_sha256: 6eddcc0a5db71bfe1c23909df9363d595b7a821d5d4558137bb0fb551dbf80bb
---

# [ComputeBufferMode](ComputeBufferMode.md).Dynamic

## Declaration

```csharp

```

### Description

Dynamic buffer.

Use this if the buffer is modified often by the CPU (by calls to [ComputeBuffer.SetData](ComputeBuffer.SetData.md) or [ComputeBuffer.BeginWrite](ComputeBuffer.BeginWrite.md)). Unity typically stores buffers of this type into GPU-visible CPU memory, to enable fast CPU uploads at the cost of GPU performance when it accesses the buffer. If the contents of the buffer are modified while the GPU is reading from it, Unity makes the GPU see the buffer contents as they were at the time the GPU command was issued. This can create extra transient copies of the buffer, which are deleted once the GPU operation is complete.
