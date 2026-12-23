---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.IndexOf.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.IndexOf.html"
source_sha256: f96478a135a2a09f677082463b246ee6d5e27a6bb894ab211ea2a1345a96cf9d
---

# [StringView](Search.StringView.md).IndexOf

## Declaration

```csharp
public int IndexOf(stringView other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A [StringView](Search.StringView.md). |
| sc | A string comparision option. |

### Returns

**int**
The first index where the [StringView](Search.StringView.md) is found, otherwise -1.

### Description

Returns the index of the first occurence of another [StringView](Search.StringView.md) within this one.

---

## Declaration

```csharp
public int IndexOf(string other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A string. |
| sc | A string comparision option. |

### Returns

**int**
The first index where the string is found, otherwise -1.

### Description

Returns the index of the first occurence of a string within the [StringView](Search.StringView.md).

---

## Declaration

```csharp
public int IndexOf(char other,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | A character. |
| sc | A string comparision option. |

### Returns

**int**
The first index where the character is found, otherwise -1.

### Description

Returns the index of the first occurence of a character within the [StringView](Search.StringView.md).
