---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.RectangleContainsScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.RectangleContainsScreenPoint.html"
source_sha256: 2a905642edc500bf5ce722d4a5251e567e181d8861ad8bec9a2bdf014baad7e8
---

# [RectTransformUtility](RectTransformUtility.md).RectangleContainsScreenPoint

## Declaration

```csharp
public static bool RectangleContainsScreenPoint(RectTransform rect,
Vector2 screenPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to test with. |
| screenPoint | The screen point to test. |

### Returns

**bool**
True if the point is inside the rectangle.

### Description

Does the RectTransform contain the screen point?

---

## Declaration

```csharp
public static bool RectangleContainsScreenPoint(RectTransform rect,
Vector2 screenPoint,
Camera cam);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to test with. |
| screenPoint | The screen point to test. |
| cam | The camera from which the test is performed from. (Optional) |

### Returns

**bool**
True if the point is inside the rectangle.

### Description

Does the RectTransform contain the screen point as seen from the given camera?

---

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to test with. |
| screenPoint | The screen point to test. |
| cam | The camera from which the test is performed from. (Optional) |
| offset | The offset to apply to the RectTransform. |

### Returns

**bool**
True if the point is inside the rectangle.

### Description

Does the RectTransform, with the given offset, contain the screen point as seen from the given camera?
