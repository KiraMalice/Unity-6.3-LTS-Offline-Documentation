---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.DestroyEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.DestroyEvent.html"
source_sha256: 00a11acf043d499418c37194506c1fd2fee7b3af3b4b3ea634e7930bb9f44782
---

# [ReferenceContext](LightTransport.ReferenceContext.md).DestroyEvent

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
