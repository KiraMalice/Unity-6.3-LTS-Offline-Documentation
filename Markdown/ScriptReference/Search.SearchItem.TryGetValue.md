---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchItem.TryGetValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchItem.TryGetValue.html"
source_sha256: 87b6cd8d8347c863197508732b8a8f635d0d14818a9a0049105a0dbb3ee1c05f
---

# [SearchItem](Search.SearchItem.md).TryGetValue(string,Field)

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Field name. |
| field | Copy of the field found. |
| context | Search context if available to resolve the search field. |

### Returns

**void**
Returns true if a field value was found.

### Description

Returns' a field's value if any. Compared to [SearchItem.TryGetField](Search.SearchItem.TryGetField.md) this method also resolved built-in field such as id, label, description, value, etc.
