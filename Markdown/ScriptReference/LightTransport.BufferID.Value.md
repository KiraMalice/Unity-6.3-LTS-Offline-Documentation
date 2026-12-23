---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BufferID.Value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BufferID.Value.html"
source_sha256: 9a6464aa1a0321f4e4b5441e7a92d8df88d57b7064609a1a499bd85cdbe69ed9
---

# [BufferID](LightTransport.BufferID.md).Value

## Declaration

```csharp
public ulong Value;
```

### Description

The underlying buffer identifier value.

This value is implementation-specific and carries the actual buffer identifier used by the device context. The interpretation of this value depends on the concrete implementation:

- **CPU Implementations:** May store memory pointers or array indices.
- **GPU Implementations:** May store OpenCL buffer objects, GPU specific device pointers, or API-specific handles.

User code should treat this value as opaque and only use it for equality comparisons or debugging purposes.
