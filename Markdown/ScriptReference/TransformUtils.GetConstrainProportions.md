---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformUtils.GetConstrainProportions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformUtils.GetConstrainProportions.html"
source_sha256: ffdc0f9d0d7a04bd669b5d56a3affcf2b9b643aa4e5704244cb073f2e7858d6f
---

# [TransformUtils](TransformUtils.md).GetConstrainProportions

## Declaration

```csharp
public static bool GetConstrainProportions(Transform transform);
```

## Declaration

```csharp
public static bool GetConstrainProportions(Transform[] transforms);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | Transform to check Constrain Proportions value for. |
| transforms | Transforms to check Constrain Proportions value for. |

### Returns

**bool**
Returns true if all passed transforms have Constrain Proportions enabled.

### Description

Returns Constrain Proportions toggle value as it is shown in the Transform Inspector window.
