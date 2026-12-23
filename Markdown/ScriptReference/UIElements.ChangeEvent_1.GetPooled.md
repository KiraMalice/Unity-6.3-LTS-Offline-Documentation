---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ChangeEvent_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ChangeEvent_1.GetPooled.html"
source_sha256: 5c4648fe292d0f82b1166506e40bc76939803457193d8d54b6c076081b6c72a3
---

# [ChangeEvent<T0>](UIElements.ChangeEvent_1.md).GetPooled

## Declaration

```csharp
public static ChangeEvent<T> GetPooled(T previousValue,
T newValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| previousValue | The previous value. |
| newValue | The new value. |

### Returns

**ChangeEvent<T>**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the given values. Use this function instead of creating new events. Events obtained using this method need to be released back to the pool. You can use `Dispose()` to release them.
