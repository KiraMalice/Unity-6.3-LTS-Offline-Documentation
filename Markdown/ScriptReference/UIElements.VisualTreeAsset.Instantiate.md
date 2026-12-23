---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualTreeAsset.Instantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualTreeAsset.Instantiate.html"
source_sha256: e6a4020a513795ab903670ee9dd41f041ca1018b739b13ff2a05e289afbb3494
---

# [VisualTreeAsset](UIElements.VisualTreeAsset.md).Instantiate

## Declaration

```csharp
public UIElements.TemplateContainer Instantiate();
```

### Returns

**TemplateContainer**
The root of the tree of VisualElements that was just cloned.

### Description

Build a tree of VisualElements from the asset.

---

## Declaration

```csharp
public UIElements.TemplateContainer Instantiate(string bindingPath);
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
