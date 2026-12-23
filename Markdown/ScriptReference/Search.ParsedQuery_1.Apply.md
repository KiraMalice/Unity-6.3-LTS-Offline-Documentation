---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ParsedQuery_1.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ParsedQuery_1.Apply.html"
source_sha256: 6f81917fb398c932c6402d76ea68ba019cbb76b4f70fa3401d68a34159527a42
---

# [ParsedQuery<T0>](Search.ParsedQuery_1.md).Apply

## Declaration

```csharp
public IEnumerable<T> Apply(IEnumerable<T> data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The data to filter. |

### Returns

**IEnumerable<T>**
A filtered IEnumerable.

### Description

Applies the filtering on an IEnumerable data set.

See [QueryEngine](Search.QueryEngine_1.md) for a complete example.
