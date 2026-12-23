---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventBase_1.GetPooled.html"
source_sha256: c148a690ca044947573dd38f4e9ce828c5533abcb9a98c8af0eda1e9881c1d1c
---

# [EventBase<T0>](UIElements.EventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled();
```

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
