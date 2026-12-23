---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.KeyboardEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.KeyboardEventBase_1.GetPooled.html"
source_sha256: 1de4ebc6ee8bd6ff6c0237e4c250799ec197a6191f6c1e94d2f5aa5c6ab8f40f
---

# [KeyboardEventBase<T0>](UIElements.KeyboardEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(char c,
KeyCode keyCode,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| c | The character for this event. |
| keyCode | The key code for this event. |
| modifiers | Event modifier keys that are active for this event. |

### Returns

**T**
An initialized event.

### Description

Gets a keyboard event from the event pool and initializes it with the given values. Use this function
instead of creating new events. Events obtained using this method need to be released back to the pool.
You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | A keyboard IMGUI event. |

### Returns

**T**
An initialized event.

### Description

Gets a keyboard event from the event pool and initializes it with the given values. Use this
function instead of creating new events. Events obtained using this method need to be released
back to the pool. You can use `Dispose()` to release them.
