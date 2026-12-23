---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MultiColumnListView.SetViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MultiColumnListView.SetViewController.html"
source_sha256: 1ca17704ca664457d24c73e7c887ed0ed65caf38ba2e8442ebb64d57384c92fb
---

# [MultiColumnListView](UIElements.MultiColumnListView.md).SetViewController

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

The controller should implement [MultiColumnListViewController](UIElements.MultiColumnListViewController.md).
