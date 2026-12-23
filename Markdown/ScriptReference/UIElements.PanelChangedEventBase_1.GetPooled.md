---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelChangedEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelChangedEventBase_1.GetPooled.html"
source_sha256: 0dc982498edf6c0852fa47f81de50b09f680f94b055474e92ac25bb7c6fa0a8e
---

# [PanelChangedEventBase<T0>](UIElements.PanelChangedEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(UIElements.IPanel originPanel,
UIElements.IPanel destinationPanel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| originPanel | Sets the originPanel property of the event. |
| destinationPanel | Sets the destinationPanel property of the event. |

### Returns

**T**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
