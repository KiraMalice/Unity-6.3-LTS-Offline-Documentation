---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseLeaveWindowEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseLeaveWindowEvent.GetPooled.html"
source_sha256: 84b160234a0e9b0f83ce8d4e6bc9bab249c8bb074b062b667e07c15afdada5d0
---

# [MouseLeaveWindowEvent](UIElements.MouseLeaveWindowEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.MouseLeaveWindowEvent GetPooled(Event systemEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| systemEvent | An IMGUI MouseLeaveWindow event. |

### Returns

**MouseLeaveWindowEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
