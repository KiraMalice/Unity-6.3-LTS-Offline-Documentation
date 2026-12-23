---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnTreeView.SetViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnTreeView.SetViewController.html"
source_sha256: 7f436ed0bac7c2fdfff62ace1e72d78281817fc171d388bb1c528d53bbdc098d
---

# [MultiColumnTreeView](UIElements.MultiColumnTreeView.md).SetViewController

## Declaration

```csharp
public void SetViewController(UIElements.CollectionViewController controller);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controller | The controller to use with this view. |

### Description

Assigns the view controller for this view and registers all events required for it to function properly.

The controller should implement [MultiColumnTreeViewController](UIElements.MultiColumnTreeViewController.md).
