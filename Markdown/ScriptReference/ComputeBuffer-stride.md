---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBuffer-stride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBuffer-stride.html"
source_sha256: b574deee3fd07afd76f1c39bd23c94f30430f522f10074c3ed117793d1195d3c
---

# [ComputeBuffer](ComputeBuffer.md).stride

## Declaration

```csharp
public int stride;
```

### Description

Size of one element in the buffer in bytes (Read Only).

Must be a multiple of 4 and less than 2048, and match the size of the buffer type in the shader. See [Compute Shaders](../Manual/class-ComputeShader.md) for cross-platform compatibility information.  
  
 The stride you declare for your compute buffer must match the stride in the buffer declaration of the shader you use it with. If the two stride values do not match, Unity may crash without warning.  
  
 Compute Buffers in Unity use Unit Stride.
Additional resources: [count](ComputeBuffer-count.md).
