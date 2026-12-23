---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase-dispatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase-dispatch.html"
source_sha256: 94c06e972734757473bba827e1e01b28a45e27656098acedd0b9c71b1a8fc4d8
---

# [EventBase](UIElements.EventBase.md).dispatch

## Declaration

```csharp
public bool dispatch;
```

### Description

Indicates whether the event is being dispatched to a visual element. An event cannot be redispatched while it being dispatched. If you need to recursively dispatch an event, it is recommended that you use a copy of the event.
