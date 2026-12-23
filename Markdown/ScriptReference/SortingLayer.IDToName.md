---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SortingLayer.IDToName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SortingLayer.IDToName.html"
source_sha256: cad651620c57e319f36009e07221fad619bcbbca29b64a347dc7eaa30ce0e73b
---

# [SortingLayer](SortingLayer.md).IDToName

## Declaration

```csharp
public static string IDToName(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The unique id of the layer. |

### Returns

**string**
The name of the layer with `id` or "<unknown layer>" for invalid id.

### Description

Returns the unique id of the layer. Will return "<unknown layer>" if an invalid id is given.
