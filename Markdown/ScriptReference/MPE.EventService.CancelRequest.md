---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.CancelRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.CancelRequest.html"
source_sha256: 01c1f66aef600032dd2e865dac42ec19155dc66acfeaf3ed1e4a744d44c3e223
---

# [EventService](MPE.EventService.md).CancelRequest

## Declaration

```csharp
public static bool CancelRequest(string eventType,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | The event to cancel. |
| message | The error message sent to the pending request. |

### Returns

**bool**
Returns true if a pending request was found and cancelled false otherwise.

### Description

Checks whether there is a pending request for a specific event and, if there is, cancels it. See [EventService.Request](MPE.EventService.Request.md) for more details on Request.
