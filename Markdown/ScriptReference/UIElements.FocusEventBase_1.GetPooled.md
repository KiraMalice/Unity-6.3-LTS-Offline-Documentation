---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FocusEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FocusEventBase_1.GetPooled.html"
source_sha256: 0f06a4afddb73f976a2d0c7e76753c6dd82794028f8a15fd74bf1b27db275997
---

# [FocusEventBase<T0>](UIElements.FocusEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(UIElements.IEventHandler target,
UIElements.Focusable relatedTarget,
UIElements.FocusChangeDirection direction,
UIElements.FocusController focusController,
bool bIsFocusDelegated);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The event target. |
| relatedTarget | The related target. |
| direction | The direction of the focus change. |
| focusController | The object that manages the focus. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
