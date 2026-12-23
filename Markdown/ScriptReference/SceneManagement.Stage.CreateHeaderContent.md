---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Stage.CreateHeaderContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Stage.CreateHeaderContent.html"
source_sha256: 446972773767c58f3cc88a9b6445a57455f765af43bc4acd6d308fd3728c6278
---

# [Stage](SceneManagement.Stage.md).CreateHeaderContent

## Declaration

```csharp
protected GUIContent CreateHeaderContent();
```

### Returns

**GUIContent**
The header content for this Stage.

### Description

Creates the header content for this Stage. Both the Hierarchy window header and Scene view breadcrumb bar use this content.

Classes inheriting from Stage should implement this method and return a GUIContent with an appropriate icon and label for the Stage.  
  
The icon should match the icon for the type of object you can edit in this stage. The label should match the name of the object you can edit in this stage (excluding extention) or the type of editing operation that you can do in this stage.
