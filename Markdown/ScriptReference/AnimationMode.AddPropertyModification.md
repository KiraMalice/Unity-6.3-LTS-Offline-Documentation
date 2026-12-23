---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationMode.AddPropertyModification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationMode.AddPropertyModification.html"
source_sha256: f3dd2d447ba80e4b2cbf17be5fff0ef6a6d54c2e4eb90f5cdde87f21ecacbfe7
---

# [AnimationMode](AnimationMode.md).AddPropertyModification

## Declaration

```csharp
public static void AddPropertyModification(EditorCurveBinding binding,
PropertyModification modification,
bool keepPrefabOverride);
```

### Parameters

| Parameter | Description |
| --- | --- |
| binding | Description of the animation clip curve being modified. |
| modification | Object property being modified. |
| keepPrefabOverride | Indicates whether to retain modifications when the targeted object is an instance of a Prefab. |

### Description

Marks a property as currently being animated.

This method uses the animation recording system to add a property to the Animation mode snapshot. A property is added when the user modifies its value through scripting, in the Inspector window, and so on.
