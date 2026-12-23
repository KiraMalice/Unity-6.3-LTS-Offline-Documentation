---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseEventBase_1.GetPooled.html"
source_sha256: 244de786766a0e69f4e5784e9eccb72c9ed47c7583df48fbf6acbff3c87bff60
---

# [MouseEventBase<T0>](UIElements.MouseEventBase_1.md).GetPooled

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

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(Vector2 position,
int button,
int clickCount,
Vector2 delta,
EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The mouse position. |
| button | The mouse button pressed. |
| clickCount | The number of consecutive mouse clicks received. |
| delta | The relative movement of the mouse compared to the mouse position when the last event was received. |
| modifiers | The modifier keys held down during the event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
public static T GetPooled(UIElements.IMouseEvent triggerEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| triggerEvent | The event that sent this event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.

---

## Declaration

```csharp
protected static T GetPooled(UIElements.IPointerEvent pointerEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pointerEvent | The pointer event that sent this event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
