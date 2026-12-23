---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int.Scale.html"
source_sha256: 65a88b37de5d249b608783bd3b1d897604e4365a7ec6c048904d0d0227333f4a
---

# [Vector3Int](Vector3Int.md).Scale

## Declaration

```csharp
public static Vector3Int Scale(Vector3Int a,
Vector3Int b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to multiply. |
| b | The second vector to multiply. |

### Returns

**Vector3Int**
A component of `a` multiplied by the same component of `b`.

### Description

Multiplies two vectors component-wise.

Every component in the result is a component of `a` multiplied by the same component of `b`.

---

## Declaration

```csharp
public void Scale(Vector3Int scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The vector to multiply by. |

### Description

Multiplies every component of this vector by the same component of `scale`.
