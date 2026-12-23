---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryState_1.ForEach.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryState_1.ForEach.html"
source_sha256: 95ec2bdef166cca8e391ee7212dbd51e6331bdffed248237b849c8fb477d8933
---

# [UQueryState<T0>](UIElements.UQueryState_1.md).ForEach

## Declaration

```csharp
public void ForEach(Action<T> funcCall);
```

### Parameters

| Parameter | Description |
| --- | --- |
| funcCall | The action to be invoked with each matching element. |

### Description

Invokes function on all elements matching the query.

---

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

Invokes function on all elements matching the query.

---

## Declaration

```csharp
public List<T2> ForEach(Func<T,T2> funcCall);
```

### Parameters

| Parameter | Description |
| --- | --- |
| funcCall | The action to be invoked with each matching element. |

### Description

Invokes function on all elements matching the query.
