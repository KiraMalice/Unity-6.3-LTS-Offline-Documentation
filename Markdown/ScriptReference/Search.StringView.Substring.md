---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView.Substring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView.Substring.html"
source_sha256: 25d0b4c86e10fe8bc487553aa541a70e38538e5a470692eb4f4ca8a301968a07
---

# [StringView](Search.StringView.md).Substring

## Declaration

```csharp
public stringView Substring(int start);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | The starting index. |

### Returns

**stringView**
A new [StringView](Search.StringView.md).

### Description

Returns a substring of the current [StringView](Search.StringView.md), starting at index **start** and until the end of the [StringView](Search.StringView.md).

This does not create another string. The substring is only a new [StringView](Search.StringView.md) with the same base string and its start and end indices modified. The starting index is an offset to the current [StringView](Search.StringView.md).

---

## Declaration

```csharp
public stringView Substring(int start,
int length);
```

### Parameters

| Parameter | Description |
| --- | --- |
| start | The starting index. |
| length | The length of the substring. |

### Returns

**stringView**
A new [StringView](Search.StringView.md).

### Description

Returns a substring of the current [StringView](Search.StringView.md), starting at index **start** and with the specified length.

This does not create another string. The substring is only a new [StringView](Search.StringView.md) with the same base string and its start and end indices modified. The starting index is an offset to the current [StringView](Search.StringView.md).
