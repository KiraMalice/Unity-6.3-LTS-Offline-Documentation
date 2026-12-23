---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEvents.ObjectChangeEventsHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEvents.ObjectChangeEventsHandler.html"
source_sha256: 9d917bb87f119eaa4e23b8ccf7c940fcaa489a6fc6550b155641f36105f430cc
---

# [ObjectChangeEvents](ObjectChangeEvents.md).ObjectChangeEventsHandler

## Declaration

```csharp
public delegate void ObjectChangeEventsHandler(ref ObjectChangeEventStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The stream of events that have been recorded since the last frame. |

### Description

The delegate used for the event publishing the object changes.
