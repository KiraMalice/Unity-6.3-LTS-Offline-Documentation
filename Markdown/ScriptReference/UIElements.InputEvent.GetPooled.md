---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.InputEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.InputEvent.GetPooled.html"
source_sha256: 496ff035842450e2544d9008f0bce37b5086ce828a1b075d9fdba7e067b65cb9
---

# [InputEvent](UIElements.InputEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.InputEvent GetPooled(string previousData,
string newData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| previousData | The text before the change occured. |
| newData | The new text. |

### Returns

**InputEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
