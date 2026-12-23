---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Equals.html"
source_sha256: 33c070547f88f4e3b85f361e9641bc2c135726528977c74c2df155c2916433af
---

# [Vector3](Vector3.md).Equals

## Declaration

```csharp
public bool Equals(object other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The object to check. |

### Returns

**bool**
True if the given object is exactly equal to this vector.

### Description

Checks if the given object is exactly equal to this vector.

Due to floating point inaccuracies, this might return false for vectors which are essentially (but not exactly) equal. Use the [== operator](Vector3-operator_eq.md) to test two vectors for approximate equality.

---

## Declaration

```csharp
public bool Equals(Vector3 other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The vector to check. |

### Returns

**bool**
True if the given vector is exactly equal to this vector.

### Description

Checks if the given vector is exactly equal to this vector.
