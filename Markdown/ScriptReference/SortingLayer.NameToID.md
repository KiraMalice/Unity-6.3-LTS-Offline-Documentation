---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SortingLayer.NameToID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SortingLayer.NameToID.html"
source_sha256: 80654e6a4ed4642f1561c38af42fc7d9826f5cc650d484e7c61b438c1642c90d
---

# [SortingLayer](SortingLayer.md).NameToID

## Declaration

```csharp
public static int NameToID(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the layer. |

### Returns

**int**
Returns the unique id of the layer with `name`.

### Description

Returns the id given the name. Will return 0 if an invalid name was given.
