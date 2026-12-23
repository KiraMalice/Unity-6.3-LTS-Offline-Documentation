---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualTreeAsset.CloneTree.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualTreeAsset.CloneTree.html"
source_sha256: 589563d6fb34ca4cc18602eebf35a14ffe46dd7f232b8ec9ebf458532b0c46a9
---

# [VisualTreeAsset](UIElements.VisualTreeAsset.md).CloneTree

## Declaration

```csharp
public UIElements.TemplateContainer CloneTree();
```

### Returns

**TemplateContainer**
The root of the tree of VisualElements that was just cloned.

### Description

Build a tree of VisualElements from the asset.

---

## Declaration

```csharp
public UIElements.TemplateContainer CloneTree(string bindingPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingPath | The path to the property that you want to bind to the root of the cloned tree. |

### Returns

**TemplateContainer**
The root of the tree of VisualElements that was just cloned.

### Description

Build a tree of VisualElements from the asset.

---

## Declaration

```csharp
public void CloneTree(UIElements.VisualElement target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | A VisualElement that will act as the root of the cloned tree. |

### Description

Builds a tree of VisualElements from the asset.
