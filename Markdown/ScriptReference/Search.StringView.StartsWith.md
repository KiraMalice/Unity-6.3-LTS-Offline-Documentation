---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.StartsWith.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.StartsWith.html"
source_sha256: 4291b5f61df404969b2cc4229c566bf0809e0b379f5b4c6a88f1e269c25706b5
---

# [StringView](Search.StringView.md).StartsWith

## Declaration

```csharp
public bool StartsWith(char c,
stringComparison stringComparison);
```

### Parameters

| Parameter | Description |
| --- | --- |
| c | A character. |
| stringComparison | A string comparison option. |

### Returns

**bool**
True if the [StringView](Search.StringView.md) starts with **c**, otherwise false.

### Description

Checks if the [StringView](Search.StringView.md) starts with the character **c**.

---

## Declaration

```csharp
public bool StartsWith(string v,
stringComparison sc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| v | A string. |
| sc | A string comparison option. |

### Returns

**bool**
True if the [StringView](Search.StringView.md) starts with **v**, otherwise false.

### Description

Checks if the [StringView](Search.StringView.md) starts with the string **v**.
