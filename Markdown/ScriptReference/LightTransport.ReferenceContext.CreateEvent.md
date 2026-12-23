---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.ReferenceContext.CreateEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.ReferenceContext.CreateEvent.html"
source_sha256: 307363e3c5cf2ef831efcdb5f2cb203d66ec8b602aebc92941b5046aa12bc85e
---

# [ReferenceContext](LightTransport.ReferenceContext.md).CreateEvent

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
