---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseTreeView.SetViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseTreeView.SetViewController.html"
source_sha256: 3a1086d15da9acc9bfc6515b243b207f9d6242783a31c6ef1e4b7ca054148e76
---

# [BaseTreeView](UIElements.BaseTreeView.md).SetViewController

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

The controller should implement [BaseTreeViewController](UIElements.BaseTreeViewController.md).
