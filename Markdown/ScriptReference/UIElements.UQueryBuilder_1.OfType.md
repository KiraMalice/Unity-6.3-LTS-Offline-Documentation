---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.OfType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.OfType.html"
source_sha256: 4b37ead00c364bc861cb9dc12efa8b001b42c084a40898a3905720889d05a081
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).OfType

## Declaration

```csharp
public UQueryBuilder<T2> OfType(string name,
params string[] classes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | If specified, will select elements with this name. |
| classes | If provided, it selects elements with all the specified classes (case sensitive, to be distinguished from Type). |

### Returns

**UQueryBuilder<T2>**
QueryBuilder configured with the associated selection rules.

### Description

Selects all elements of the specified Type (eg: Label, Button, ScrollView, etc).

---

## Declaration

```csharp
public UQueryBuilder<T2> OfType(string name,
string className);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | If specified, will select elements with this name. |
| className | If specified, will select elements with the given class (not to be confused with Type). |

### Returns

**UQueryBuilder<T2>**
QueryBuilder configured with the associated selection rules.

### Description

Selects all elements of the specified Type (eg: Label, Button, ScrollView, etc).
