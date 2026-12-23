---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TreeView-unbindItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TreeView-unbindItem.html"
source_sha256: 9d29419cb8eb97fb60d16f2918ab7cfec87619761ac292353d2daf9e87dd59eb
---

# [TreeView](UIElements.TreeView.md).unbindItem

## Declaration

```csharp
public Action<VisualElement,int> unbindItem;
```

### Description

Callback for unbinding a data item from the VisualElement.

The method called by this callback receives the VisualElement to unbind, and the index of the
element to unbind it from.  
  
 **Note:**: Setting this callback without also setting bindItem might cause unexpected behavior.
This is because the default implementation of bindItem expects the default implementation of unbindItem.
