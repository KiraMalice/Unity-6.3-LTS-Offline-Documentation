---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.GetNativeArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.GetNativeArray.html"
source_sha256: 97e8107ef22f6f10cab777c0403d20734bfacd55a631de83cf04546fe330b950
---

# [ReferenceContext](LightTransport.ReferenceContext.md).GetNativeArray

## Declaration

```csharp
public NativeArray<byte> GetNativeArray(LightTransport.BufferID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the buffer to get the underlying NativeArray from. |

### Returns

**NativeArray<byte>**
The NativeArray of bytes for a given [BufferID](LightTransport.BufferID.md).

### Description

Get the NativeArray used for storing buffers in the context.

The reference context is using NativeArray for storing the contents of buffers. This method will return the array.
