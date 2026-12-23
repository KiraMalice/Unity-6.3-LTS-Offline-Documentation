---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2Int.ToString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2Int.ToString.html"
source_sha256: 8361c5900181aa1629bfbf667196e54331bd8ee3aa875b6de599ef5ead36209c
---

# [Vector2Int](Vector2Int.md).ToString

## Declaration

```csharp
public string ToString();
```

### Returns

**string**
A formatted string for this vector.

### Description

Formats this vector as a string.

---

## Declaration

```csharp
public string ToString(string format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A numeric format string. |

### Returns

**string**
A formatted string for this vector.

### Description

Formats this vector as a string, using a given numeric format.

---

## Declaration

```csharp
public string ToString(string format,
IFormatProvider formatProvider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | A numeric format string. |
| formatProvider | An object that specifies culture-specific formatting. |

### Returns

**string**
A formatted string for this vector.

### Description

Formats this vector as a string, using a given numeric format and culture-specific formatting.
