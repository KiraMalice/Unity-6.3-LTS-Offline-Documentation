---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyContainer.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyContainer.Accept.html"
source_sha256: 25cc7c11e945367227949050f8004cc12e568903360a0dc77c92256025f12436
---

# [PropertyContainer](Unity.Properties.PropertyContainer.md).Accept

## Declaration

```csharp
public static void Accept(Unity.Properties.IPropertyBagVisitor visitor,
TContainer container,
Unity.Properties.VisitParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor. |
| container | The container to visit. |
| parameters | The visit parameters to use. |

### Description

Visit the specified using the specified .

---

## Declaration

```csharp
public static void Accept(Unity.Properties.IPropertyVisitor visitor,
ref TContainer container,
ref Unity.Properties.PropertyPath path,
Unity.Properties.VisitParameters parameters);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor. |
| container | The container to visit. |
| path | The property path to visit. |
| parameters | The visit parameters to use. |

### Description

Visit the specified using the specified at the given [PropertyPath](Unity.Properties.PropertyPath.md).
