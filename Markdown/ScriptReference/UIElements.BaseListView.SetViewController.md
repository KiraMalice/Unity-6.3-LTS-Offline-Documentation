---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.BaseListView.SetViewController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.BaseListView.SetViewController.html"
source_sha256: 6855b222ab57948d4322e2a47978b31868cdf6e971206d4acaa910ff70485a30
---

# [BaseListView](UIElements.BaseListView.md).SetViewController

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

The controller should implement [BaseListViewController](UIElements.BaseListViewController.md).
