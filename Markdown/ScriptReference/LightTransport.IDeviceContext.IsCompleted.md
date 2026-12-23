---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.IsCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.IsCompleted.html"
source_sha256: a1a4e17f6653a19a14335d9550d578845cd2f39a152a001f90f9e7a0f6b32e9d
---

# [IDeviceContext](LightTransport.IDeviceContext.md).IsCompleted

## Declaration

```csharp
public bool IsCompleted(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event to query. |

### Returns

**bool**
True if the asynchronous operation has completed.

### Description

Returns true if the asynchronous operation completed.

This method returns immediately and does not wait for the operation to complete. Use Flush to force the device implementation to start processing commands. Use [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) to busy-wait for a specific event.
