---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.Wait.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.Wait.html"
source_sha256: bdd686f1b58ea4c4d77f5b93000b55654c0620c87a9c2877a31f17a4eab7a028
---

# [ReferenceContext](LightTransport.ReferenceContext.md).Wait

## Declaration

```csharp
public bool Wait(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event. |

### Returns

**bool**
Returns true of the event completed successfully.

### Description

Wait for an asynchronous event.

The [ReferenceContext](LightTransport.ReferenceContext.md) implementation of the [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) method will return immediately because the context doesn't use a queue.
