---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.EventID.Value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.EventID.Value.html"
source_sha256: d0409c14fb99a6d2a337920ae584a6b6cd3a02876d8ca7782ca20b75c459f642
---

# [EventID](LightTransport.EventID.md).Value

## Declaration

```csharp
public ulong Value;
```

### Description

The underlying event identifier value.

This value is implementation-specific and carries the actual event identifier used by the device context. The interpretation of this value depends on the concrete implementation:

- **CPU Implementations:** May store thread handles, condition variables, or other synchronization primitives.
- **GPU Implementations:** May store OpenCL event objects, CUDA event handles, or API-specific synchronization objects.

User code should treat this value as opaque and only use it for equality comparisons or debugging purposes.
