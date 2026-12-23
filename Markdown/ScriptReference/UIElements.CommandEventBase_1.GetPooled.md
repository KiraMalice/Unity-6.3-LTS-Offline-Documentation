---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CommandEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CommandEventBase_1.GetPooled.html"
source_sha256: 7a81481614599315e6bc7d95a7b4db7f176c8df6b193ddad27fab8aba5f7362e
---

# [CommandEventBase<T0>](UIElements.CommandEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI command event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(string commandName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| commandName | The command name. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
