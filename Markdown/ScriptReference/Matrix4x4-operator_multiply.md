---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4-operator_multiply.html"
source_sha256: e41f4625e087b9eee70c05f3312d2e2c70c5e0967058914aaddb918e05dbdb56
---

# [Matrix4x4](Matrix4x4.md).operator \*

## Declaration

```csharp
public static Matrix4x4 operator *(Matrix4x4 lhs,
Matrix4x4 rhs);
```

### Description

Multiplies two matrices.

The returned result is `lhs` \* `rhs`.

---

## Declaration

```csharp
public static Vector4 operator *(Matrix4x4 lhs,
Vector4 vector);
```

### Description

Transforms a [Vector4](Vector4.md) by a matrix.
