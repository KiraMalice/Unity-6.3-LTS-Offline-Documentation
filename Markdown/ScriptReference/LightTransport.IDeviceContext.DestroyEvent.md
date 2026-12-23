---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.IDeviceContext.DestroyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.IDeviceContext.DestroyEvent.html"
source_sha256: e763be823801c6cc393b7d746abb9131ec4f7c16d9b0eba139e19ee6d00aa823
---

# [IDeviceContext](LightTransport.IDeviceContext.md).DestroyEvent

## Declaration

```csharp
public void DestroyEvent(LightTransport.EventID id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | ID of the event to destroy. |

### Description

Destroy the event with the given ID. You should call this to free temporary resources associated with an event. Attempting to use the event after it has been destroyed, for example using [IDeviceContext.Wait](LightTransport.IDeviceContext.Wait.md) or [IDeviceContext.IsCompleted](LightTransport.IDeviceContext.IsCompleted.md) will result in undefined behavior.
