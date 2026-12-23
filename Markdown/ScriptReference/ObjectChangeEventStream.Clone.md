---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.Clone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.Clone.html"
source_sha256: 40a4715c79cbcfdd90f7583913a3fb2baf9bd9bd5e64b58d67d92fd3be40ff65
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).Clone

## Declaration

```csharp
public ObjectChangeEventStream Clone(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use to allocate the memory for the copy. |

### Returns

**ObjectChangeEventStream**
A copy of the stream that contains the same events, but in a separate memory lcoation.

### Description

Creates a copy of this stream with the specified allocator.

Depending on the allocator used, the resulting copy needs to be manually disposed by the caller.
