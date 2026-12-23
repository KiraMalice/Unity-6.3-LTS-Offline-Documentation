---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TransitionEventBase_1.AffectsProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TransitionEventBase_1.AffectsProperty.html"
source_sha256: dffb57803272804ff32776ca7970f8741603fbb49fa1a341be0a7e2628e0b453
---

# [TransitionEventBase<T0>](UIElements.TransitionEventBase_1.md).AffectsProperty

## Declaration

```csharp
public bool AffectsProperty(UIElements.StylePropertyName stylePropertyName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stylePropertyName | The property to check against. |

### Returns

**bool**
true if the [ITransitionEvent](UIElements.ITransitionEvent.md) affects the specified property; otherwise, false.

### Description

Determines whether the [ITransitionEvent](UIElements.ITransitionEvent.md) affects the specified property.
