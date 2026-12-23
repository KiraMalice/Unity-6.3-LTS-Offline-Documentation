---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.NavigationMoveEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.NavigationMoveEvent.GetPooled.html"
source_sha256: 70fee21cacd9a707500c8ffa7d955df7e2bf81f20dd3d4011a0e2b84b02a63db
---

# [NavigationMoveEvent](UIElements.NavigationMoveEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.NavigationMoveEvent GetPooled(Vector2 moveVector,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| moveVector | The move vector. |
| modifiers | The modifier keys held down during the event. |

### Returns

**NavigationMoveEvent**
An initialized navigation event.

### Description

Gets an event from the event pool and initializes it with the given values.
Use this function instead of creating new events.
Events obtained from this method should be released back to the pool using Dispose().

---

## Declaration

```csharp
public static UIElements.NavigationMoveEvent GetPooled(UIElements.NavigationMoveEvent.Direction direction,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| direction | The logical direction of the navigation. |
| modifiers | The modifier keys held down during the event. |

### Returns

**NavigationMoveEvent**
An initialized navigation event.

### Description

Gets an event from the event pool and initializes it with the given values.
Use this function instead of creating new events.
Events obtained from this method should be released back to the pool using Dispose().

This method doesn't set any move vector. See other overload of the method for more information.
