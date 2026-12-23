---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.SerializedObjectChangeEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.SerializedObjectChangeEvent.GetPooled.html"
source_sha256: bb58b94a6b9aba005e87a0a24ad110221994425e2375ccb86e4b8d75177c8a89
---

# [SerializedObjectChangeEvent](UIElements.SerializedObjectChangeEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.SerializedObjectChangeEvent GetPooled(SerializedObject value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The SerializedObject that changed. |

### Returns

**SerializedObjectChangeEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the values provided. Use this function instead of
creating new events. Events obtained using this method need to be released back to the pool.
You can use `Dispose()` to release them.
