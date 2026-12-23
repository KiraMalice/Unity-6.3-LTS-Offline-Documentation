---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.Scale.html"
source_sha256: ba9f9e08a5f26be8f321d8afc95318cb088116ba85d7d37cd43221a4e11bac48
---

# [Vector2Int](Vector2Int.md).Scale

## Declaration

```csharp
public static Vector2Int Scale(Vector2Int a,
Vector2Int b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to multiply by `b`. |
| b | The vector to multiply `a` by. |

### Returns

**Vector2Int**
A component of `a` multiplied by the same component of `b`.

### Description

Multiplies two vectors component-wise.

Every component in the result is a component of `a` multiplied by the same component of `b`.

---

## Declaration

```csharp
public void Scale(Vector2Int scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The vector to multiply by. |

### Description

Multiplies every component of this vector by the same component of `scale`.
