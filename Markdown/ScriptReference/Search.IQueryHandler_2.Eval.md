---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.IQueryHandler_2.Eval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.IQueryHandler_2.Eval.html"
source_sha256: 3a418a0fbfd4eece20a811ce1eb299cccf27292b2eadb9d1f635868e1d3c3772
---

# [IQueryHandler<T0,T1>](Search.IQueryHandler_2.md).Eval

## Declaration

```csharp
public bool Eval(TData element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | A single object to be tested. |

### Returns

**bool**
True if the object passes the query, false otherwise.

### Description

Implement this function to evaluate the query on a single element.

---

## Declaration

```csharp
public IEnumerable<TData> Eval(TPayload payload);
```

### Parameters

| Parameter | Description |
| --- | --- |
| payload | The input data of the query. |

### Returns

**IEnumerable<TData>**
An enumerable of type TData.

### Description

Implement this function to evaluate the query on a payload.
