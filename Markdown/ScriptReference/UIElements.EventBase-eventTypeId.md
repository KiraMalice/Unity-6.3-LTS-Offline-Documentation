---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase-eventTypeId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase-eventTypeId.html"
source_sha256: 7baf358ac70975ffeaf2d957502e7d9b6a7e03407d5e777eefdd1c09addc7a10
---

# [EventBase](UIElements.EventBase.md).eventTypeId

## Declaration

```csharp
public long eventTypeId;
```

### Description

Retrieves the type ID for this event instance.

This property provides an alternative to the `is` operator
for checking whether a given event is of the expected type
on platforms or build settings where that operator has performance overhead.
