---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferMode.Immutable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferMode.Immutable.html"
source_sha256: b843f4f4f36d8a6f7ca438ae146cb831718c9cb3c547ca252ba4b2a57ef92c18
---

# [ComputeBufferMode](ComputeBufferMode.md).Immutable

## Declaration

```csharp

```

### Description

Static buffer, only initial upload allowed by the CPU

The buffer is not modified by the CPU apart from optionally providing the initial contents of the buffer at buffer creation time. Unity typically stores these buffers in the GPU-only memory (where available). Compute shaders and other GPU operations are allowed to modify the contents of the buffer.
