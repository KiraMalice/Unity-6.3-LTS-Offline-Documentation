---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerEventBase_1.GetPooled.html"
source_sha256: 9eccc98d7ba5993116c02490da9310d10a4eb7e94e577bfebf628bba36f32129
---

# [PointerEventBase<T0>](UIElements.PointerEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI mouse event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events.
Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(Touch touch,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| touch | A [Touch](Touch.md) structure from the InputManager. |
| modifiers | The modifier keys held down during the event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events.
Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(PenData pen,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pen | A [PenData](PenData.md) structure from the InputManager containing pen event information. |
| modifiers | The modifier keys held down during the event. |

### Returns

**T**
An initialized event.

### Description

Gets a pointer event from the event pool and initializes it with the given values. Use this function instead of creating new events.
Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(UIElements.IPointerEvent triggerEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| triggerEvent | The event that sent this event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events.
Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
