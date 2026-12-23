---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.Wait.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.Wait.html"
source_sha256: 312c94fad063bbf8de13535101ee679fe9dbfb838542b2029bc9459ea4bcf65e
---

# [IDeviceContext](LightTransport.IDeviceContext.md).Wait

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
Returns true if the event completed successfully.

### Description

Wait for an asynchronous event.

This is a blocking method which stalls the current CPU thread until the operation represented by the EventID is complete. Adding a stall can have a significant performance impact during regular execution. To avoid stalls, call this function at the end of your sequence of operations.
