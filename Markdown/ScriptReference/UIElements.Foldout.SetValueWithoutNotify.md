---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Foldout.SetValueWithoutNotify.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Foldout.SetValueWithoutNotify.html"
source_sha256: f42f4b560e7389293caa3774aed21c448b19f425cddb38059f23fc9f6e0c04aa
---

# [Foldout](UIElements.Foldout.md).SetValueWithoutNotify

## Declaration

```csharp
public void SetValueWithoutNotify(bool newValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| newValue | The new value of the foldout |

### Description

Sets the value of the Foldout's Toggle sub-element, but does not notify the rest of the hierarchy of the change.

This is useful when you want to change the Foldout's Toggle value without triggering events. For example, let's say you
set up a Foldout to trigger an animation, but you only want to trigger the animation when a user clicks the Foldout's Toggle,
not when you change the Toggle's value via code (for example, inside another validation). You could use this method
change the value "silently".
