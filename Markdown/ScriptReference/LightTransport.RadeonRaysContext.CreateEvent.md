---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.RadeonRaysContext.CreateEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.RadeonRaysContext.CreateEvent.html"
source_sha256: f8f0a5a5f3520c9c922617596ffe731b2d52d7e50d75d1907e1a84ee0f70c617
---

# [RadeonRaysContext](LightTransport.RadeonRaysContext.md).CreateEvent

## Declaration

```csharp
public LightTransport.EventID CreateEvent();
```

### Returns

**EventID**
ID of newly created event.

### Description

Creates a new event.

The event may be passed to [IDeviceContext.ReadBuffer](LightTransport.IDeviceContext.ReadBuffer.md) and [IDeviceContext.WriteBuffer](LightTransport.IDeviceContext.WriteBuffer.md) to track when the corresponding read or write finishes. Once the event is no longer needed, it should be destroyed using [IDeviceContext.DestroyEvent](LightTransport.IDeviceContext.DestroyEvent.md).
