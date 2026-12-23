---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.IsRequestPending.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.IsRequestPending.html"
source_sha256: d313b3d54fb973348222cf851d91100b16d75b23250dac962aeecc188a89b263
---

# [EventService](MPE.EventService.md).IsRequestPending

## Declaration

```csharp
public static bool IsRequestPending(string eventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | Event type name. |

### Returns

**bool**
True if there is a pending request for this event. False otherwise.

### Description

Checks whether a request is pending on a specific event. For more information about Request, see [EventService.Request](MPE.EventService.Request.md).
