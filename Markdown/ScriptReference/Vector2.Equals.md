---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Equals.html"
source_sha256: 7ed475055f78ee991ac72ccafa3d01b6394ee4d6768a710c281856a82c61aaa1
---

# [Vector2](Vector2.md).Equals

## Declaration

```csharp
public bool Equals(object other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The vector to compare. |

### Returns

**bool**
True if the given vector is exactly equal to this vector.

### Description

Determines if the given vector is exactly equal to this vector.

Due to floating point inaccuracies, this might return false for vectors which are essentially (but not exactly) equal. Use the [== operator](Vector2-operator_eq.md) to test two vectors for approximate equality.

---

## Declaration

```csharp
public bool Equals(Vector2 other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The vector to compare. |

### Returns

**bool**
True if the given vector is exactly equal to this vector.

### Description

Checks if the given vector is exactly equal to this vector.
