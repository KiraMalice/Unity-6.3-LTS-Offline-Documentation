---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.UsageFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.UsageFlags.html"
source_sha256: 43c7d8a6c65e13d82823b762feaa4834962d691a26991135faba0c3348f5dbb5
---

# UsageFlags

enumeration

## Declaration

```csharp

```

### Description

The intended usage of a GraphicsBuffer.

Provide the intended usage (mode) when creating a GraphicsBuffer.  
  
[GraphicsBuffer.UsageFlags.None](GraphicsBuffer.UsageFlags.None.md) lets you update the data using [GraphicsBuffer.SetData](GraphicsBuffer.SetData.md).  
  
[GraphicsBuffer.UsageFlags.LockBufferForWrite](GraphicsBuffer.UsageFlags.LockBufferForWrite.md) lets you write to the buffer using [GraphicsBuffer.LockBufferForWrite](GraphicsBuffer.LockBufferForWrite.md). See [GraphicsBuffer.UsageFlags.LockBufferForWrite](GraphicsBuffer.UsageFlags.LockBufferForWrite.md) for information on limitations and considerations to take when using this mode.  
  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md) class, [GraphicsBuffer constructor](GraphicsBuffer-ctor.md)

### Properties

| Property | Description |
| --- | --- |
| [None](GraphicsBuffer.UsageFlags.None.md) | Sets the update mode flags to None. This is the default update mode. |
| [LockBufferForWrite](GraphicsBuffer.UsageFlags.LockBufferForWrite.md) | Enable the LockBufferForWrite and UnlockBufferAfterWrite methods on the GraphicsBuffer. CAUTION: when using this flag, ensure that you do not introduce memory read/write hazards. |
