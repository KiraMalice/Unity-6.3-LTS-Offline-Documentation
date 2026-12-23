---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryListBlockAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryListBlockAttribute-ctor.html"
source_sha256: a6df0aa3ab62855a39467836520920d09faf8e21b15dd4ff67a106dbcceb20ab
---

# QueryListBlockAttribute Constructor

## Declaration

```csharp
public QueryListBlockAttribute(string category,
string name,
string id,
string op);
```

## Declaration

```csharp
public QueryListBlockAttribute(string category,
string name,
string[] ids,
string op);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | Category of the block. |
| name | Display name of the block. |
| id | Filter id of the block for which to display this list block. |
| op | Default operator fo the filter block. |
| ids | Set of IDs for which this list block will be applied too. |

### Description

Register a list block for a given filter.
