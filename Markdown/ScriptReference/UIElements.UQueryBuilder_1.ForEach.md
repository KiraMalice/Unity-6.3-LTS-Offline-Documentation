---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.ForEach.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.ForEach.html"
source_sha256: 2d9bb125871ba6e4e2061facbc7811d81ee703f82dce682be6a78526d0386f8c
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).ForEach

## Declaration

```csharp
public void ForEach(List<T2> result,
Func<T,T2> funcCall);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | Each return value will be added to this list. |
| funcCall | The function to be invoked with each matching element. |

### Description

Convenience overload, shorthand for Build().ForEach().

---

## Declaration

```csharp
public List<T2> ForEach(Func<T,T2> funcCall);
```

### Parameters

| Parameter | Description |
| --- | --- |
| funcCall | The function to be invoked with each matching element. |

### Description

Convenience overload, shorthand for Build().ForEach().

---

## Declaration

```csharp
public void ForEach(Action<T> funcCall);
```

### Parameters

| Parameter | Description |
| --- | --- |
| funcCall | The function to be invoked with each matching element. |

### Description

Convenience overload, shorthand for Build().ForEach().
