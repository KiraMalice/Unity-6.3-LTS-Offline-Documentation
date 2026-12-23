---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Equals.html"
source_sha256: 5cd5bd5114d52f14620a0d998422eee2d9b86d361bed4cf0004286062f40fbbd
---

# [Vector4](Vector4.md).Equals

## Declaration

```csharp
public bool Equals(object other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The object to compare against this vector. |

### Returns

**bool**
`true` if `other` is a [Vector4](Vector4.md) that is exactly equal to this vector, otherwise `false`.

### Description

Compares two vectors to each other and evaluates if they are equal.

Due to floating point inaccuracies, this might return false for vectors which are essentially (but not exactly) equal. Use the [== operator](Vector4-operator_eq.md) to test two vectors for approximate equality.

---

## Declaration

```csharp
public bool Equals(Vector4 other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The vector to compare against this vector. |

### Returns

**bool**
`true` if the given vector is exactly equal to this vector, otherwise `false`.

### Description

Compares two vectors to each other and evaluates if they are equal.

Due to floating point inaccuracies, this might return false for vectors which are essentially (but not exactly) equal. Use the [== operator](Vector4-operator_eq.md) to test two vectors for approximate equality.
