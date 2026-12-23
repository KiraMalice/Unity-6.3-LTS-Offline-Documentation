---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.StringView-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.StringView-ctor.html"
source_sha256: 5bbbb0f554ace8410cd1db0d0fdaf94dd2fa2614e1672aa0aaf7760154c6b492
---

# StringView Constructor

## Declaration

```csharp
public StringView(string baseString);
```

### Parameters

| Parameter | Description |
| --- | --- |
| baseString | The base string. |

### Description

Constructs a [StringView](Search.StringView.md) over an entire string.

---

## Declaration

```csharp
public StringView(string baseString,
int startIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| baseString | The base string. |
| startIndex | The starting index of the view. |

### Description

Constructs a [StringView](Search.StringView.md) from a string, starting at index **startIndex**.

---

## Declaration

```csharp
public StringView(string baseString,
int startIndex,
int endIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| baseString | The base string. |
| startIndex | The starting index of the view. |
| endIndex | The exclusive ending index of the view. |

### Description

Constructs a [StringView](Search.StringView.md) from a string, starting at index **startIndex** and ending at, but not including, index **endIndex**.
