---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.Builder.ToStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.Builder.ToStream.html"
source_sha256: fc3c21996089a5bae59573d03b17741ae57df0de26ac647dcc7aabd854e33b0e
---

# [ObjectChangeEventStream.Builder](ObjectChangeEventStream.Builder.md).ToStream

## Declaration

```csharp
public ObjectChangeEventStream ToStream(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use for the new stream. |

### Returns

**ObjectChangeEventStream**
A new stream that contains all events recorded in this instance at the time of the function call.

### Description

Copies the data collected in this instance into a new [ObjectChangeEventStream](ObjectChangeEventStream.md) instance.

Calling this method does not affect the internal state of this instance. You can construct multiple independent streams from one builder.
