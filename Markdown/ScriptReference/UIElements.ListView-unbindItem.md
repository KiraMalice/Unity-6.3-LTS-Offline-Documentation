---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ListView-unbindItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ListView-unbindItem.html"
source_sha256: 64b2cb6a338c64cf8047b965332bab0daa4860f587b5c201d81d3a36ffa76dce
---

# [ListView](UIElements.ListView.md).unbindItem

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
