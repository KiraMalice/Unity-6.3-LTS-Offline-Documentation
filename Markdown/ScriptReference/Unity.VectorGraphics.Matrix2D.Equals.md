---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.Matrix2D.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.Matrix2D.Equals.html"
source_sha256: 237fd447b849761034dc01cccc7d902f20196e2fb9eabbcbddc7e14b6eb201e9
---

# [Matrix2D](Unity.VectorGraphics.Matrix2D.md).Equals

## Declaration

```csharp
public bool Equals(object other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other matrix to compare with |

### Returns

**bool**
True when the matrix is equal to "other"

### Description

Checks if two matrices are equal.

Used to allow Matrix3x3s to be used as keys in hash tables.

---

## Declaration

```csharp
public bool Equals(Unity.VectorGraphics.Matrix2D other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other matrix to compare with. |

### Returns

**bool**
True if the matrices are equal, false otherwise.

### Description

Checks if this matrix is equal to another Matrix2D.
