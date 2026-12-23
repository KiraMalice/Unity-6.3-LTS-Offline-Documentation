---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.Children.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.Children.html"
source_sha256: 9f665518267f09dabf519fa1287bc3a7e624ae1ff35d98851b0c3d1909886f90
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).Children

## Declaration

```csharp
public UQueryBuilder<T2> Children(string name,
params string[] classes);
```

### Description

Selects all direct child elements of elements matching the previous rules.

```csharp
 // Get all direct children of root that are buttons and have classes "health-button" or "unity-button".
 var buttons = root.Query().Children<Button>(classes: new[] { "health-button", "unity-button" });
```

---

## Declaration

```csharp
public UQueryBuilder<T2> Children(string name,
string className);
```

### Description

Selects all direct child elements of elements matching the previous rules.

```csharp
 // Get all children, recursively, of root that are buttons and have class "health-button".
 var buttons = root.Query().Children<Button>(className: "health-button");
```
