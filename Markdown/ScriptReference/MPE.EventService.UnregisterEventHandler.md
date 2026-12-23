---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.EventService.UnregisterEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.EventService.UnregisterEventHandler.html"
source_sha256: 209c3994fe286171b9cd394a91d2a2d66bb47ba36ab64aef79de8330c956fa41
---

# [EventService](MPE.EventService.md).UnregisterEventHandler

## Declaration

```csharp
public static void UnregisterEventHandler(string eventType,
Func<string,object[],object> handler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventType | The event to unregister from. |
| handler | The handler to unregister. |

### Description

Unregisters a handler from a specific event.
