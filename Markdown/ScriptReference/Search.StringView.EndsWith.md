---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.EndsWith.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.EndsWith.html"
source_sha256: d1cfeaee4b8fcec4f3cdddedcea54c073313fbf76083e05650e8e2b9c10acd6b
---

# [StringView](Search.StringView.md).EndsWith

## Declaration

```csharp
public bool EndsWith(char c,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| c | A character. |
| sc | A string comparison option. |

### Returns

**bool**
True if the [StringView](Search.StringView.md) ends with **c**, otherwise false.

### Description

Checks if the [StringView](Search.StringView.md) ends with the character **c**.

---

## Declaration

```csharp
public bool EndsWith(string v,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | A string. |
| sc | A string comparison option. |

### Returns

**bool**
True if the [StringView](Search.StringView.md) ends with **v**, otherwise false.

### Description

Checks if the [StringView](Search.StringView.md) ends with the string **v**.
