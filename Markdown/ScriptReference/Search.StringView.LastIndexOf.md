---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.LastIndexOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.LastIndexOf.html"
source_sha256: 69cf8c1e3aeb2dbd65595c697cbe1438479d4ddabb8f276f090a3980949ecf62
---

# [StringView](Search.StringView.md).LastIndexOf

## Declaration

```csharp
public int LastIndexOf(stringView other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A [StringView](Search.StringView.md). |
| sc | A string comparision option. |

### Returns

**int**
The last index where the [StringView](Search.StringView.md) is found, otherwise -1.

### Description

Returns the index of the last occurence of another [StringView](Search.StringView.md) within this one.

---

## Declaration

```csharp
public int LastIndexOf(string other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A string. |
| sc | A string comparision option. |

### Returns

**int**
The last index where the string is found, otherwise -1.

### Description

Returns the index of the last occurence of a string within the [StringView](Search.StringView.md).

---

## Declaration

```csharp
public int LastIndexOf(char other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A character. |
| sc | A string comparision option. |

### Returns

**int**
The last index where the character is found, otherwise -1.

### Description

Returns the index of the last occurence of a character within the [StringView](Search.StringView.md).
