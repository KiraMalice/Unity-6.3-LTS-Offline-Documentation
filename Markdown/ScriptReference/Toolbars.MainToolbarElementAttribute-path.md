---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarElementAttribute-path.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarElementAttribute-path.html"
source_sha256: 219e26e50ade953a89b95f113deabc6c7fe6a8f01e6ebd4e260e0af345e65944
---

# [MainToolbarElementAttribute](Toolbars.MainToolbarElementAttribute.md).path

## Declaration

```csharp
public string path;
```

### Description

The unique identifier of this toolbar element.

This path specifies the element to refresh when you use [MainToolbar.Refresh](Toolbars.MainToolbar.Refresh.md) to refresh the visual or state of a toolbar element. To group elements together in the main toolbar context menu use the `/` delimiter in the path. For example, "My Elements/My Button".
