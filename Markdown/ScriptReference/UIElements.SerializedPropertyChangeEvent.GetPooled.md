---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.SerializedPropertyChangeEvent.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.SerializedPropertyChangeEvent.GetPooled.html"
source_sha256: 0a4db4d6c6cd806e925c7db9645b1110f74642d52ce37391ebb73cbf8b95449f
---

# [SerializedPropertyChangeEvent](UIElements.SerializedPropertyChangeEvent.md).GetPooled

## Declaration

```csharp
public static UIElements.SerializedPropertyChangeEvent GetPooled(SerializedProperty value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The SerializedProperty that changed. |

### Returns

**SerializedPropertyChangeEvent**
An initialized event.

### Description

Gets an event from the event pool and initializes it with the values provided.
Use this function instead of creating new events. Events obtained using this method need to be
released back to the pool. You can use `Dispose()` to release them.
