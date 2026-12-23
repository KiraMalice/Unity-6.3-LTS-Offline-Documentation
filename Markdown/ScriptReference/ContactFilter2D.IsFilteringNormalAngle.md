---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactFilter2D.IsFilteringNormalAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactFilter2D.IsFilteringNormalAngle.html"
source_sha256: e289dfc02640b5cd40c165f2b4365a77ce4610bfd8bef5ad03a6ca23a460f158
---

# [ContactFilter2D](ContactFilter2D.md).IsFilteringNormalAngle

## Declaration

```csharp
public bool IsFilteringNormalAngle(Vector2 normal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| normal | The normal used to calculate an angle. |

### Returns

**bool**
Returns true when `normal` is excluded by the filter and false if otherwise.

### Description

Checks if the angle of `normal` is within the normal angle range to be filtered.

Filtering is defined as including or excluding objects based upon a specific condition. Normal angle filtering checks an angle and includes it when it is within the normal angle range and excludes it if otherwise.
IsFilteringNormalAngle returns true when [useNormalAngle](ContactFilter2D-useNormalAngle.md) is set to true and the angle is outside the normal angle range defined by [minNormalAngle](ContactFilter2D-minNormalAngle.md) and [maxNormalAngle](ContactFilter2D-maxNormalAngle.md). This indicates the angle is filtered which means it should be excluded. IsFilteringNormalAngle returns false if otherwise.
**Note:**: Setting [useOutsideNormalAngle](ContactFilter2D-useOutsideNormalAngle.md) to true inverts the function behavior and it returns opposite results.
Additional resources: [useNormalAngle](ContactFilter2D-useNormalAngle.md), ::ref:minNormalAngle & [maxNormalAngle](ContactFilter2D-maxNormalAngle.md).

---

## Declaration

```csharp
public bool IsFilteringNormalAngle(float angle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| angle | The angle used for comparison in the filter. |

### Returns

**bool**
Returns true when `angle` is excluded by the filter and false if otherwise.

### Description

Checks if the `angle` is within the normal angle range to be filtered.

Filtering is defined as including or excluding objects based upon a specific condition. Normal angle filtering checks an angle and includes it when it is within the normal angle range and excludes it if otherwise.
IsFilteringNormalAngle returns true when [useNormalAngle](ContactFilter2D-useNormalAngle.md) is set to true and the angle is outside the normal angle range defined by [minNormalAngle](ContactFilter2D-minNormalAngle.md) and [maxNormalAngle](ContactFilter2D-maxNormalAngle.md). This indicates the angle is filtered which means it should be excluded. IsFilteringNormalAngle returns false if otherwise.
**Note:**: Setting [useOutsideNormalAngle](ContactFilter2D-useOutsideNormalAngle.md) to true inverts the function behavior and it returns opposite results.
Additional resources: [useNormalAngle](ContactFilter2D-useNormalAngle.md), ::ref:minNormalAngle & [maxNormalAngle](ContactFilter2D-maxNormalAngle.md).
