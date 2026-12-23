---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.Contains.html"
source_sha256: 75b3b51fb4c40c08d81015aba7dbc992c7b8ee195c04e8db2a165bf1b02c388d
---

# [StringView](Search.StringView.md).Contains

## Declaration

```csharp
public bool Contains(char c,
stringComparison ordinal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| c | A character. |
| ordinal | A string comparison option. |

### Returns

**bool**
True if the character is found, otherwise false.

### Description

Checks if a character is contained in the [StringView](Search.StringView.md).

---

## Declaration

```csharp
public bool Contains(string s,
stringComparison ordinal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | A string. |
| ordinal | A string comparison option. |

### Returns

**bool**
True if the string is found, otherwise false.

### Description

Checks if a string is contained in the [StringView](Search.StringView.md).

---

## Declaration

```csharp
public bool Contains(stringView s,
stringComparison ordinal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | A [StringView](Search.StringView.md). |
| ordinal | A string comparison option. |

### Returns

**bool**
True if the [StringView](Search.StringView.md) is found, otherwise false.

### Description

Checks if a [StringView](Search.StringView.md) is contained in the [StringView](Search.StringView.md).
