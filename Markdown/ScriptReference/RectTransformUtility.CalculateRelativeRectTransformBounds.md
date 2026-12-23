---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.CalculateRelativeRectTransformBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.CalculateRelativeRectTransformBounds.html"
source_sha256: fdaf370bbf36a851aa589c73452b6124764b89da065adfcf5e066bd7eb619a3a
---

# [RectTransformUtility](RectTransformUtility.md).CalculateRelativeRectTransformBounds

## Declaration

```csharp
public static Bounds CalculateRelativeRectTransformBounds(Transform root,
Transform child);
```

## Declaration

```csharp
public static Bounds CalculateRelativeRectTransformBounds(Transform trans);
```

### Parameters

| Parameter | Description |
| --- | --- |
| root | The Transform to use when converting from world to local space. |
| child | The parent Transform object whose RectTransform children will be encapsulated. |
| trans | The Transform to both search for RectTransform children and convert into world to local space. |

### Returns

**Bounds**
A Bounds object representing the encapsulated bounds in local space relative to the root Transform.

### Description

Creates a Bounds object that encapsulates all the child RectTransform objects found in the `child` parameter, and converts the resulting bounds into local space relative to the `root` transform.
