---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TransitionEventBase_1.GetPooled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TransitionEventBase_1.GetPooled.html"
source_sha256: ff662483e64f33eaac1c9af9f743f1e6dbcca33762b1f877555ef695d1cdaf7a
---

# [TransitionEventBase<T0>](UIElements.TransitionEventBase_1.md).GetPooled

## Declaration

```csharp
public static T GetPooled(UIElements.StylePropertyName stylePropertyName,
double elapsedTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stylePropertyName | The name of the style property. |
| elapsedTime | The elapsed time. |

### Returns

**T**
An initialized transition event.

### Description

Gets an event from the event pool and initializes it with the given values.
Use this function instead of creating new events.
Events obtained from this method should be released back to the pool using Dispose().
