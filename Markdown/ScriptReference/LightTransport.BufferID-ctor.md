---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.BufferID-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.BufferID-ctor.html"
source_sha256: 104808fa2eb976bd9554d1942ca4b14883288c197d121eef8494936368208cb6
---

# BufferID Constructor

## Declaration

```csharp
public BufferID(ulong value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to construct the BufferID. |

### Description

Create a new BufferID.

Creates a BufferID from a raw value. This constructor can be used to create BufferIDs from handles or pointers.  
  
The value is implementation-specific and can represent:

- Memory pointers in CPU implementations.
- GPU buffer handles in GPU implementations.
- Indices into internal buffer tables or other implementation-defined identifiers.

**Note:** This is an advanced feature that permits unsafe code for advanced use cases. BufferIDs should typically be obtained through [IDeviceContext.CreateBuffer](LightTransport.IDeviceContext.CreateBuffer.md) rather than constructing them manually.
