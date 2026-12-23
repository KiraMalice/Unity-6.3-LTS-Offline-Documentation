---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.EventID-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.EventID-ctor.html"
source_sha256: 8c7a0beacc5f8897ff9c6a1915bff18e003a4ac848424770f1db6c85777b759b
---

# EventID Constructor

## Declaration

```csharp
public EventID(ulong value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value is used by the implementation and can be interpreted as a memory pointer or other implementation specific data. |

### Description

Construct a new EventID object.

Creates an EventID from a raw value. This constructor is primarily used to create EventIDs from internal handles.  
  
The value is implementation-specific and can represent:

- Event handles or fences in GPU implementations.
- Thread synchronization objects in CPU implementations.
- Other implementation-defined identifiers.

**Note:** User code should typically obtain EventIDs through [IDeviceContext.CreateEvent](LightTransport.IDeviceContext.CreateEvent.md) rather than constructing them manually.
