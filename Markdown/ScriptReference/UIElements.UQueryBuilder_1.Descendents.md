---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.Descendents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.Descendents.html"
source_sha256: 454d7b6ca6d7e34c173ce4a9a3bdfb4e40682399cb7a432161fe141d676b84a5
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).Descendents

## Declaration

```csharp
public UQueryBuilder<T2> Descendents(string name,
params string[] classNames);
```

### Description

Selects all elements, recursively, that are descendants of currently matching ancestors.

```csharp
 // Get all children, recursively, of root that are buttons and have classes "health-button" or "unity-button".
 var buttons = root.Query().Descendents<Button>(classNames: new[] { "health-button", "unity-button" });
```

---

## Declaration

```csharp
public UQueryBuilder<T2> Descendents(string name,
string classname);
```

### Description

Selects all elements, recursively, that are descendants of currently matching ancestors.

```csharp
 // Get all children, recursively, of root that are buttons and have class "health-button".
 var buttons = root.Query().Descendents<Button>(classname: "health-button");
```
