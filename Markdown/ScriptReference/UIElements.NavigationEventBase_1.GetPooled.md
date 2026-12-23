---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.NavigationEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.NavigationEventBase_1.GetPooled.html"
source_sha256: e1c734e10ce99d41061259ceb670a6b2f15f6f7635dfeeda1b13fffbcc6ae84f
---

# [NavigationEventBase<T0>](UIElements.NavigationEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(EventModifiers modifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modifiers | The modifier keys held down during the event. |
| deviceType | The type of device this event was created from. |

### Returns

**T**
An initialized navigation event.

### Description

Gets an event from the event pool and initializes it with the given values.
Use this function instead of creating new events.
Events obtained from this method should be released back to the pool using Dispose().
