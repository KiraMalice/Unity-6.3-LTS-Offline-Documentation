---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ParsedQuery_2.Apply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ParsedQuery_2.Apply.html"
source_sha256: 5c5c01162c0137365872361cd94374b17f79da1a80bedc44308fc1a1e542900a
---

# [ParsedQuery<T0,T1>](Search.ParsedQuery_2.md).Apply

## Declaration

```csharp
public IEnumerable<TData> Apply(TPayload payload);
```

### Parameters

| Parameter | Description |
| --- | --- |
| payload | The data to filter. |

### Returns

**IEnumerable<TData>**
A filtered IEnumerable.

### Description

Applies the filtering on a payload.
