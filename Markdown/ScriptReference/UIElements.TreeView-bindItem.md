---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TreeView-bindItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TreeView-bindItem.html"
source_sha256: 69eae3b30fef8add01b93e80dc3f932edec84ec1633a5190f1088e35a600985c
---

# [TreeView](UIElements.TreeView.md).bindItem

## Declaration

```csharp
public Action<VisualElement,int> bindItem;
```

### Description

Callback for binding a data item to the visual element.

The method called by this callback receives the VisualElement to bind, and the index of the
element to bind it to.  
  
 If this property and makeItem are not set, Unity will try to bind to a SerializedProperty if
bound, or simply set text in the created Label.  
  
 **Note:**: Setting this callback without also setting unbindItem might result in unexpected behavior.
This is because the default implementation of unbindItem expects the default implementation of bindItem.
